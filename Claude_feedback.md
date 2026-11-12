# Feedback on commit `9c0fc74` ("Add package skill deployment and agent setup documentation")

Reviewed against `AGENT_PROJECT_SETUP.md` and everything decided in the
design conversation that produced it. Covered in detail: `agent_skill.py`,
`agent_skill_template.py`, `tests/test_agent_skill.py`,
`tests/test_agent_skill_packaging.py`, `AGENTS.md`, `README_AGENT_SKILLS.md`,
`CLAUDE.md`, `.claude/CLAUDE.md`, `setup.py`, `pyproject.toml`,
`tests/conftest.py`, and the renamed `README*.md` files.

## Overall assessment

The implementation is solid. I traced through the preflight/write-safety
logic, the symlink-escape and normalization-collision handling, the
packaging test's wheel/sdist assertions, and the `sys.path` arithmetic in
`conftest.py`, and found no functional bug in any of it. One real issue is
worth fixing before calling this done: Graphify guidance is duplicated
across three files, and the copies have already drifted apart.

## Finding: Graphify guidance duplicated across three files (fix this)

- `AGENTS.md` has its own `## graphify` section near the bottom, *and* a
  separate "Investigation and validation" paragraph earlier that says
  nearly the same thing ("Use the existing Graphify graph for
  relationships, callers, dependencies, and change impact...").
- `CLAUDE.md` has a second, independently-written `## graphify` section,
  even though `CLAUDE.md` already does `@AGENTS.md` — which loads
  `AGENTS.md`'s own graphify section automatically. The two copies have
  already diverged: `AGENTS.md`'s version includes a "dirty
  `graphify-out/` files are expected after hooks or incremental updates;
  that's not a reason to skip graphify" bullet that `CLAUDE.md`'s copy is
  missing.
- `.claude/CLAUDE.md` has a *third*, differently-worded version of the
  same "when the user types `/graphify`..." instruction.
  `.graphifyignore`'s own comment — "Do not index vendored Graphify
  instructions or generated skill stubs" — confirms this file is
  Graphify's own generated artifact (alongside `.agents/`,
  `.claude/skills/`, `.codex/`), not something meant to be hand-edited or
  reconciled by hand.

This directly cuts against `AGENT_PROJECT_SETUP.md`'s own principle:
"Ionbus doesn't invent paths or installation behavior for Graphify." Three
copies of the same guidance — one of which is actually owned by Graphify's
installer — is exactly the drift that principle exists to prevent, and
it's not hypothetical here; one divergence already exists between the
`AGENTS.md` and `CLAUDE.md` copies.

**Recommendation:** consolidate to one copy in `AGENTS.md` (merge its own
two overlapping sections into one coherent one), delete `CLAUDE.md`'s
duplicate `## graphify` section entirely since the `@AGENTS.md` import
already covers it, and leave `.claude/CLAUDE.md` alone as Graphify-managed
content rather than trying to fold it in anywhere.

## Everything else reviewed and confirmed correct

### `agent_skill.py`

- `skill_name()` correctly lowercases and hyphenates, then validates
  length and character safety separately from the initial import-name
  format check.
- `resource_parts()` rejects absolute paths on both Windows
  (`PureWindowsPath(...).drive`, UNC `\\server\share`, `C:` prefixes) and
  POSIX (leading `/`), plus `..`, `.`, and empty path components anywhere
  in the path, not just at the start.
- `read_resource()` uses `resources.files(package).joinpath(...).read_text()`
  — the current, non-deprecated `importlib.resources` API — and checks
  `hasattr(package, "__path__")` to reject a plain module passed where a
  package is required. Verified this works for zip-imported packages too
  (`test_read_zip_package`), matching the module's own docstring claim.
- `generate_skill()`'s stub embeds an ownership marker
  (`metadata: import-package: <name>`) that lets `_preflight` distinguish
  a genuine cross-package name collision (hard error, `--force` cannot
  override) from an ordinary content conflict (`--force` can override).
  This is a clean solution to a subtlety the design doc didn't spell out
  a mechanism for.
- `destination()` checks path containment via `is_relative_to` *and*
  rejects a symlinked final path — and `test_reject_destination_symlink_escape`
  confirms a symlinked intermediate directory (e.g. `.agents` itself
  pointing outside the project) is also caught, since containment is
  checked against the fully resolved path.
- `install()`'s scope validation (`(project is None) == (not user)`)
  is correct for all four input combinations (checked by hand against
  the truth table) and exists as a second line of defense behind
  argparse's own mutually-exclusive-required group, since `install()` is
  a documented reusable function, not just a CLI target.
- Preflight-then-write ordering is correct: `test_all_destinations_preflight_before_writing`
  confirms that when one of two platforms conflicts, *neither* gets
  written — the succeeding platform's directory is never created.
- Partial-failure reporting is correct: `test_partial_failure_reports_completed_and_failed_destinations`
  confirms exact completed/failed/not-attempted destinations are named
  when one write fails mid-installation.
- Exit codes match the documented contract exactly (`0`/`1`/`2`), including
  argparse's own `SystemExit(2)` for missing required arguments landing on
  the same `OPERATIONAL_ERROR` value by construction.

### `agent_skill_template.py`

Correctly minimal — stdlib-only, no dependency on `agent_skill.py` itself,
explicitly documents that it's a design outline and not a runnable
fallback, and lists the validation/write-safety concerns an adapter still
needs to implement.

### Tests

Both `tests/test_agent_skill.py` and `tests/test_agent_skill_packaging.py`
are thorough:

- Packaging test builds an isolated copy of the repo in a temp directory
  and runs `setup.py sdist bdist_wheel` in a **subprocess**, so the
  `sys.path` mutation in `conftest.py` (added to prefer this checkout over
  another installed `ionbus_utils`) cannot leak into it. The
  wheel-resource-reading test additionally strips `PYTHONPATH` from the
  subprocess environment as extra insurance. No isolation gap here.
- `test_wheel_and_sdist_package_guides_without_graph_outputs` asserts both
  that the required resources (`README_AI.md`, per-module `.md` files,
  per-subpackage `README.md`, `agent_skill.py`, `agent_skill_template.py`)
  are present, and that `graphify-out/`, `tests/`, `APS_todo.md`, and
  `AGENT_PROJECT_SETUP.md` are absent from both the wheel and the sdist.
- Editable-install and zip-import cases are both covered
  (`test_editable_install_reads_source_guides`, `test_read_zip_package`),
  matching the design's "works whether installed, editable, or a raw
  checkout" requirement.

### `setup.py` / `pyproject.toml`

- Switched from a hand-rolled directory-name blocklist to
  `find_packages(exclude=(...))`. Since `find_packages()` only recognizes
  directories containing `__init__.py`, `graphify-out/`, `.agents/`,
  `.claude/`, `.codex/`, and `build/` were never actually at risk of being
  swept in as packages regardless of the exclude list — but the change is
  still a real simplification and the explicit `tests`/`build`/`dist`
  exclusions are reasonable belt-and-suspenders.
- `package_data={"": ["README*.md"], ...}` is a clean way to cover
  `README.md`/`README_AI.md`/`README_PIP.md`/`README_AGENT_SKILLS.md` (and
  each subpackage's own `README.md`) with one glob keyed to "all
  packages," rather than enumerating every README variant by hand.
- `include_package_data=False` paired with the explicit `package_data`
  list ensures nothing gets swept in accidentally beyond what's
  enumerated — verified by the packaging test's negative assertions.
- `pyproject.toml`'s `readme = "README_PIP.md"` pointer update is a
  correct one-line change matching the rename.

### `tests/conftest.py`

`sys.path.insert(0, str(Path(__file__).resolve().parents[2]))` looks off
at first glance (three `.parent` hops from `tests/conftest.py` seems like
one too many), but it's actually correct for this repo's layout: the
checkout directory itself is named `ionbus_utils` and *is* the package
(source lives at the repository root, not inside a nested subdirectory),
so the directory that needs to be on `sys.path` is the checkout's
**parent**, not the checkout root. `parents[2]` from `tests/conftest.py`
lands exactly there.

### Renamed `README.md`

Confirmed all in-repo links were updated to match the new filenames
(`crypto_utils/README.md`, `git_utils/README.md`, `yaml_utils/README.md`),
and a new "Agent Skills" section was added pointing to `README_AI.md`,
`README_AGENT_SKILLS.md`, and `AGENTS.md`.

## Net

Merge as-is once the Graphify duplication is consolidated. Nothing else
found needs changing.

## Corrections and revised recommendation

The original review above is preserved as the review of commit `9c0fc74`.
The following corrections supersede its consolidation recommendation and
the packaging claims identified here:

1. **All three Graphify instruction blocks are installer-managed.** Graphify's
   Claude installer writes root `CLAUDE.md` and `.claude/CLAUDE.md`; its Codex
   installer writes the `## graphify` section in `AGENTS.md`. Their overlap was
   produced by those installers. Reinstalling or upgrading can replace the
   sections or restore a deleted section. Keep them managed by Graphify and
   document that custom project instructions belong outside them. Preserve
   the root `CLAUDE.md` import of `@AGENTS.md`.
2. **The wheel and sdist exclusion assertions differ.** The wheel checks
   exclude Graphify output, tests, `APS_todo.md`, and `AGENT_PROJECT_SETUP.md`.
   The sdist check excludes Graphify output only. The original review overstated
   the sdist coverage; it did not verify exclusion of tests or planning docs.
3. **The old package discovery had a real risk.** Its directory enumeration and
   regex blocklist did not require `__init__.py` and did not exclude
   `graphify-out/`. Switching to `find_packages()` fixed that behavior; it was
   more than a simplification of already safe discovery.
4. **The generated-output exclusion test previously had no such build input.**
   The fixture removed `graphify-out/` before building. Its archive assertions
   could therefore pass without exercising package discovery or data-file
   exclusion. The follow-up fixture creates dummy `graph.json` and
   `GRAPH_REPORT.md` files inside the disposable checkout before the build,
   verifies that both inputs exist, and checks that both archives omit the
   generated-output directory.

Revised recommendation: document Graphify's ownership and strengthen the
packaging exclusion test. These follow-up changes implement that recommendation
while preserving Graphify's generated sections and the original review.
No change to the skill installer's runtime logic is indicated by these findings.
