# Releasing IonBus Utils

Activate a Python 3.11+ environment with setuptools 71+, wheel and
`ionbus-build[release]>=0.0.1.0,<2`. Install Conda Build and Anaconda
Client for Conda releases. See the [IonBus Build guide](https://github.com/ionbus/ionbus_build#build-and-publish)
for setup, credentials, release modes and recovery.

The wrappers invoke the installed helper with the active Python.
On Windows replace `./release.sh` with `release.bat`. With no arguments
they build only the Python packages for the current tag.

1. Run `python -m pytest tests/ -q`. Check the release commit on a clean
   `main`. Use a subject marker such as `#minor` for the intended increment.
   The wrapper uses standard IonBus Build rules. The legacy
   `git_utils.auto_tag` command pushes all local tags and is unnecessary.
2. Run `./release.sh build --tag --dry-run`. Verify the proposed tag and
   filenames. Make sure the release commit is on `origin/main` before
   publishing.
3. Run `./release.sh build --tag` to create an annotated local tag and build
   the wheel, source archive and Conda package. If HEAD is already tagged,
   omit `--tag`. Inspect `dist/` and `dist/conda/noarch/`.
4. Preview with `./release.sh send --dry-run`. When ready to publish, run
   `./release.sh send`. Conda uploads first. If interrupted, check the
   destinations before retrying. Use `send-pip` or `send-conda` for a
   wholly outstanding destination.
5. Push the specific tag using the command printed on success. Verify the
   published packages in separate environments outside the checkout.

The shared tool passes `IONBUS_BUILD_VERSION_IONBUS_UTILS` to both builds.
The Conda recipe requires it when rendering. Ordinary source builds use
`get_version()` to read Git or the sdist metadata. Keep `_version.py` at
the repository root, ignored in Git and included in distributions.
