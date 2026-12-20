# Graph Report - ionbus_utils  (2026-12-20)

## Corpus Check
- 75 files · ~52,146 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 2, .in 1, .bat 1)

## Summary
- 1871 nodes · 2583 edges · 133 communities (42 shown, 91 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 67 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `33a97224`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Package-owned agent skill mechanism
- Logging guide
- base_git.py
- time_utils.py
- pandas
- test_pandas_utils.py
- TestEncryptDecrypt
- TestCreateAuthFile
- TestGetLogfileName
- test_cache_utils.py
- Crypto utilities and authentication management
- os
- cache_utils.py
- agent_skill.py
- test_agent_skill.py
- TestDictClass
- TestExceptionToString
- TestIntToBase
- PDYaml
- test_time_utils.py
- TestLogIf
- SimpleConfig
- test_git_utils.py
- TestGetAuthDictionary
- pytest
- group_utils.py
- TestGetFileHash
- TestToDate
- test_yaml_utils.py
- general.py
- TestConvertStringToFloat
- TestGetValueHash
- deploy.py
- TestLoggerSetup
- TestToDateIsoformat
- logging_utils.py
- subprocess
- test_general.py
- TestEnumerate
- TestArgParseRangeAction
- typing
- TestBaseToInt
- TestPlatformDetection
- conftest.py
- TestYyyymmddToDate
- TestGetUserName
- TestIsNonStringSequence
- TestStringToEnumValue
- Enumerate
- TestRemoveComments
- TestGetGroupsForUser
- SubProcessPopenObject
- TestUuidBaseN
- test_crypto_utils.py
- TestCleanupUsername
- TestCommaJoinList
- release.sh
- subprocess_utils.py
- TestGetValue
- TestTreeInit
- TestAsString
- TestGenObject
- TestLoadJsonString
- TestGetGroupMembers
- TestFirstDayOfMonth
- TestLastDayOfMonth
- TestEnsureDateIsIsoString
- TestCommaSemiRe
- TestLeadingUnderRe
- TestNewlineRe
- TestParentChildRelationships
- TestDictToNamedtuple
- TestTemporarilyChangeDir
- TestSpaceRe
- auth_utils.py
- TestListToCommaString
- json
- TestMultilineCommaJoin
- TestRecursivelyUppercaseDictKeys
- TestTimestampedUniqueId
- TestFirstDayOfNextMonth
- TestWarnOnce
- TestNoticeLevelRegistered
- TestNonLetterLikeRe
- TestNonDigitRe
- argparse
- re
- crypto_utils.py
- TestRoundTrip
- TestStrEnum
- Agent Setup for Ionbus-Style Python Libraries
- test_logging_utils.py
- base_utils.py
- TestFromYamlString
- test_release.py
- Pip runtime dependency constraints
- TestGzipFile
- TestLogException
- Any
- TestGetCryptoKeysDict
- TestTouchFile
- TestToSingleList
- TestFilterStringRepOfList
- ionbus_utils agent API and usage guide
- exceptions.py
- test_file_utils.py
- TestFileModifyTime
- TestGetModuleFilepath
- agent_skill_template.py
- gzip
- Git repository, version and submodule utilities
- ionbus_utils human documentation
- Utility module documentation catalog
- ionbus-utils
- TestGenerateKey
- TestUpdateAuthFile
- TestMoveSingleFile
- TestTimestampedId
- PDYaml hierarchical Pydantic configuration
- get_https_cert_filename
- shutil
- TestDecompressAndDecodeFromBase64
- dict_to_namedtuple
- package_version_tuple
- temporarily_change_dir
- get_child_pids_linux
- RELEASING.md

## God Nodes (most connected - your core abstractions)
1. `TestEnumerate` - 25 edges
2. `PDYaml` - 23 edges
3. `Package-owned agent skill mechanism` - 21 edges
4. `Review of commit 9c0fc74 with superseding corrections` - 17 edges
5. `Enumerate` - 14 edges
6. `get_git_command_output_as_string()` - 13 edges
7. `TestIntToBase` - 13 edges
8. `SimpleConfig` - 13 edges
9. `install()` - 13 edges
10. `ionbus_utils agent API and usage guide` - 13 edges

## Surprising Connections (you probably didn't know these)
- `Conda runtime dependencies` --semantically_similar_to--> `Pip runtime dependency constraints`  [INFERRED] [semantically similar]
  conda-recipe/meta.yaml → requirements.txt
- `Conda conditional Python backports` --semantically_similar_to--> `Pip conditional Python backports`  [INFERRED] [semantically similar]
  conda-recipe/meta.yaml → requirements.txt
- `AES-GCM credential files and environment discovery` --semantically_similar_to--> `Encrypted authentication YAML creation`  [INFERRED] [semantically similar]
  README_AI.md → crypto_utils/README.md
- `Commit-hashtag Git auto-versioning` --semantically_similar_to--> `Hashtag-driven version tag generation`  [INFERRED] [semantically similar]
  README_AI.md → git_utils/README.md
- `Hierarchical DataFrame rollup for tree-grid UIs` --semantically_similar_to--> `Hierarchical get_value search order`  [INFERRED] [semantically similar]
  README_AI.md → yaml_utils/README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Real generated build inputs support wheel and sdist Graphify exclusion assertions** — claude_feedback_generated_exclusion_inputs, claude_feedback_wheel_exclusions, claude_feedback_sdist_exclusions, claude_feedback_historical_empty_fixture [EXTRACTED 1.00]
- **One-package deployment requires an importable target, explicit platform/scope and version-aware stub** — readme_agent_skills_shared_installer, readme_agent_skills_import_target, readme_agent_skills_explicit_scope, readme_agent_skills_platform_destinations, readme_agent_skills_thin_stub [EXTRACTED 1.00]
- **Time and identity conventions in persisted operational artifacts** — cache_utils_dated_pickle_cache, file_utils_logfile_name_contract, time_utils_timezone_contract [INFERRED 0.75]
- **PDYaml typed credentials and hierarchical configuration** — crypto_utils_readme_typed_credentials, yaml_utils_readme_pdyaml, yaml_utils_readme_hierarchical_lookup, yaml_utils_readme_tree_initialization, readme_ai_pdyaml_defaults [INFERRED 0.85]
- **Resource contract, write safety and artifact verification** — agent_project_setup_import_package_contract, readme_agent_skills_preflight, readme_agent_skills_atomic_writes, aps_todo_artifact_checks, aps_todo_windows_validation [INFERRED 0.95]

## Communities (133 total, 91 thin omitted)

### Community 0 - "Package-owned agent skill mechanism"
Cohesion: 0.08
Nodes (34): Raw checkout parent on sys.path, Agent and terminal incremental deep refresh forms, Working on ionbus_utils, README_AI and Graphify maintenance after changes, Graphify scoped structural queries, Pytest and Ruff validation, Post-implementation Graphify refresh, Explicit @AGENTS.md import (+26 more)

### Community 1 - "Logging guide"
Cohesion: 0.07
Nodes (36): cache_filename documented contract, Cache utilities guide, InMemoryCache documented contract, get_latest_cache_filename documented contract, load_cache documented contract, Cache OpsGenie error alerting, Cache state auto-generated keys, File utilities guide (+28 more)

### Community 2 - "base_git.py"
Cohesion: 0.05
Nodes (24): all_submodule_status(), auto_generate_tag(), BadStages, _get_branch(), get_current_branch(), get_git_command_output(), get_git_command_output_as_string(), get_latest_tag() (+16 more)

### Community 3 - "time_utils.py"
Cohesion: 0.06
Nodes (11): datetime_from_date_and_time(), datetime_from_time_and_date_start_time(), ensure_time(), ensure_timezone(), ensure_timezone_or_none(), is_timezone(), minutes_offset(), now_nyc() (+3 more)

### Community 4 - "pandas"
Cohesion: 0.07
Nodes (22): date_partition_range(), date_partition_value(), ensure_date_is_iso_string(), first_day_of_month(), first_day_of_next_month(), last_day_of_month(), to_date(), to_date_isoformat() (+14 more)

### Community 5 - "test_pandas_utils.py"
Cohesion: 0.04
Nodes (16): test_add_and_remove_from_frame(), test_create_rolled_up_frame_simple(), test_dataframe_to_markdown_aligns_string_dtypes(), test_filter_rows_from_frame(), test_frame_regex_column_reorder(), test_get_first_value_with_query(), test_ordered_list_of_columns_with_regex(), test_replace_rows_from_frame() (+8 more)

### Community 9 - "test_cache_utils.py"
Cohesion: 0.08
Nodes (8): InMemoryCache, test_cache_filename_defaults(), test_cache_filename_keep_date_as_string(), test_get_latest_cache_filename(), test_load_cache_prefers_today(), test_load_cache_raises_when_no_data_and_not_allowed(), test_load_cache_uses_previous_when_missing_today(), TestInMemoryCache

### Community 10 - "Crypto utilities and authentication management"
Cohesion: 0.22
Nodes (8): Encrypted authentication YAML creation, Named credential file registry with custom env_name, Crypto utilities and authentication management, Named AES-GCM keys in IBU_AESGCM, Credentials returned as a PDYaml subclass, AES-GCM credential files and environment discovery, IBU_LOG_DIR, IBU_AESGCM and IBU_AUTH, PDYaml Pydantic v2 model

### Community 11 - "os"
Cohesion: 0.13
Nodes (9): file_modify_time(), format_size(), get_file_hash(), get_logfile_name(), get_module_filepath(), get_module_name(), gzip_file(), move_single_file() (+1 more)

### Community 12 - "cache_utils.py"
Cohesion: 0.21
Nodes (3): cache_filename(), get_latest_cache_filename(), load_cache()

### Community 13 - "agent_skill.py"
Cohesion: 0.12
Nodes (15): _apply_installation(), destination(), generate_skill(), install(), Installation, main(), _preflight(), read_resource() (+7 more)

### Community 14 - "test_agent_skill.py"
Cohesion: 0.09
Nodes (7): package_factory(), test_atomic_failure_preserves_existing_file(), test_normalization_collision_cannot_be_forced(), test_partial_failure_reports_completed_and_failed_destinations(), test_platform_destinations(), test_reject_unsafe_resources(), test_reject_unsafe_skill_names()

### Community 16 - "TestExceptionToString"
Cohesion: 0.15
Nodes (3): TestExceptionToString, inner(), outer()

### Community 20 - "test_time_utils.py"
Cohesion: 0.13
Nodes (8): test_datetime_from_date_and_time(), test_datetime_from_time_and_date_start_time_rolls_forward(), test_ensure_time_invalid_string_raises(), test_ensure_time_parses_string_and_int(), test_ensure_time_with_timedelta_unit(), test_ensure_timezone_or_none_handles_known_codes(), test_ensure_timezone_unknown_raises(), test_time_priority_queue()

### Community 22 - "SimpleConfig"
Cohesion: 0.11
Nodes (3): SimpleConfig, TestPDYamlBasics, TestSerialization

### Community 23 - "test_git_utils.py"
Cohesion: 0.09
Nodes (11): test_auto_generate_tag_ignores_github_pr_suffix(), test_auto_generate_tag_increments_minor(), fake_git_output(), test_clean_branch_name_replaces_non_letters(), test_get_repo_name_handles_ssh_and_https(), test_git_arg_parser_flags(), test_git_branch_locations_not_repo(), test_git_branch_locations_parses() (+3 more)

### Community 25 - "pytest"
Cohesion: 0.20
Nodes (7): _git(), _history(), test_conflicting_markers(), test_invalid_previous_tag(), test_legacy_cli(), test_legacy_errors(), test_legacy_tags()

### Community 26 - "group_utils.py"
Cohesion: 0.18
Nodes (4): get_group_members(), get_groups_for_user(), _get_uid_for_username_linux_only(), get_user_name()

### Community 29 - "test_yaml_utils.py"
Cohesion: 0.10
Nodes (6): ChildConfig, DefaultValuesConfig, ParentConfig, TestCreate, TestFromYamlFile, TestReadYamlFile

### Community 30 - "general.py"
Cohesion: 0.08
Nodes (10): as_string(), cleanup_username(), convert_string_to_float(), get_user_email(), get_value_hash(), list_to_comma_string(), multiline_comma_join(), recursively_uppercase_dict_keys() (+2 more)

### Community 33 - "deploy.py"
Cohesion: 0.11
Nodes (12): _clean_branch_name(), create_new_repo(), deploy_arg_parser(), _finish_new_branch_setup(), get_base_and_info(), get_repo_name(), main_deploy_func(), OneOrTwoAction (+4 more)

### Community 36 - "logging_utils.py"
Cohesion: 0.07
Nodes (18): add_log_file(), BadLogConfigError, _ensure_notice_level(), _get_log_level_int(), _get_log_level_str(), get_logger(), log_critical_if(), log_debug_if() (+10 more)

### Community 37 - "subprocess"
Cohesion: 0.20
Nodes (4): built_artifacts(), test_editable_install_reads_source_guides(), test_guide_and_linked_resource_readable_from_wheel(), test_wheel_and_sdist_package_guides_without_graph_outputs()

### Community 38 - "test_general.py"
Cohesion: 0.14
Nodes (3): TestCompressAndEncodeAsBase64, TestFilterStringRepOfDict, TestLoadJson

### Community 41 - "typing"
Cohesion: 0.12
Nodes (3): GenObject, _get_root(), _set_root_this_thread()

### Community 44 - "conftest.py"
Cohesion: 0.20
Nodes (4): auth_env(), crypto_key_env(), temp_dir(), temp_file()

### Community 58 - "subprocess_utils.py"
Cohesion: 0.16
Nodes (5): get_command_output(), get_command_output_as_string(), kill_proc(), popen(), proc_still_running()

### Community 76 - "auth_utils.py"
Cohesion: 0.14
Nodes (7): add_auth_yaml_file(), create_auth_file(), get_auth_credentials(), get_auth_credentials_pdyaml(), get_auth_dictionary(), update_auth_file(), update_auth_from_command_line()

### Community 78 - "json"
Cohesion: 0.20
Nodes (4): load_class_from_file(), load_json(), load_json_string(), remove_comments()

### Community 87 - "argparse"
Cohesion: 0.20
Nodes (3): setup_args(), main(), setup_args()

### Community 89 - "crypto_utils.py"
Cohesion: 0.20
Nodes (6): decrypt_password(), encrypt_password(), generate_key(), _get_crypto_aesgcm(), _get_crypto_key(), _get_crypto_keys_dict()

### Community 92 - "Agent Setup for Ionbus-Style Python Libraries"
Cohesion: 0.13
Nodes (11): Canonical README and agent filenames, Agent Setup for Ionbus-Style Python Libraries, Separate adaptation template with deferred fallback, Traversable UTF-8 resource reading, Shared standard-library agent_skill installer, Cross-platform and distribution validation matrix, Agent Project Setup implementation checklist, Shared skill deployment implementation (+3 more)

### Community 94 - "base_utils.py"
Cohesion: 0.16
Nodes (6): base_to_int(), int_to_base(), is_mac(), is_windows(), is_wsl(), uuid_baseN()

### Community 96 - "test_release.py"
Cohesion: 0.23
Nodes (5): _run(), test_failed_tag_lookup(), test_help_without_activation(), test_invalid_environment(), test_release_preview()

### Community 98 - "Pip runtime dependency constraints"
Cohesion: 0.26
Nodes (13): Conda conditional Python backports, Conda package recipe, Conda ionbus_utils import smoke test, Conda noarch pip build, Conda ionbus-utils distribution metadata, Conda runtime dependencies, cryptography runtime dependency, Python dependency requirements (+5 more)

### Community 103 - "Any"
Cohesion: 0.22
Nodes (4): comma_join_list(), is_non_string_sequence(), string_to_enum_value(), to_single_list()

### Community 108 - "ionbus_utils agent API and usage guide"
Cohesion: 0.28
Nodes (7): Hierarchical DataFrame rollup for tree-grid UIs, ionbus_utils agent API and usage guide, PDYaml hierarchical defaults and tree initialization, Thread-safe TimePriorityQueue scheduling, Contextual logger and warn_once behavior, Concurrent utility safety guarantees, Hierarchical get_value search order

### Community 114 - "gzip"
Cohesion: 0.29
Nodes (3): compress_and_encode_as_base64(), decompress_and_decode_from_base64(), open_using()

### Community 115 - "Git repository, version and submodule utilities"
Cohesion: 0.38
Nodes (7): Generate, create and push an annotated tag, Git command output and batch execution, Git repository, version and submodule utilities, Pre-push verification and BadStages, Submodule state inspection, Hashtag-driven version tag generation, Commit-hashtag Git auto-versioning

### Community 116 - "ionbus_utils human documentation"
Cohesion: 0.29
Nodes (6): Package agent skill installation, Compact base62 and padded UUID identifiers, ionbus_utils human documentation, Comment-tolerant JSON and compressed file utilities, Pip installation or Git submodule consumption, Repository pytest workflow

### Community 117 - "Utility module documentation catalog"
Cohesion: 0.33
Nodes (6): Import-package resource contract, Wheel, source archive and editable resource checks, Utility module documentation catalog, Pip distribution and editable installation, ionbus_utils package-index description, Concise utility module overview

### Community 123 - "PDYaml hierarchical Pydantic configuration"
Cohesion: 0.60
Nodes (3): PDYaml hierarchical Pydantic configuration, YAML file, URL and string factory methods, Deterministic dictionary, JSON and YAML serialization

## Ambiguous Edges - Review These
- `Legacy core_utils names in time examples` → `Utility module documentation catalog`  [AMBIGUOUS]
  time_utils.md · relation: conceptually_related_to

## Knowledge Gaps
- **18 isolated node(s):** `ionbus-utils`, `Separate adaptation template with deferred fallback`, `Traversable UTF-8 resource reading`, `Shared standard-library agent_skill installer`, `Windows Python 3.11 implementation validation` (+13 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 861 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **91 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestEnumerate` connect `TestEnumerate` to `pathlib`, `Enumerate`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **What connects `ionbus-utils`, `Separate adaptation template with deferred fallback`, `Traversable UTF-8 resource reading` to the rest of the system?**
  _18 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Package-owned agent skill mechanism` be split into smaller, more focused modules?**
  _Cohesion score 0.07910014513788098 - nodes in this community are weakly interconnected._
- **Why does `TestLogIf` connect `TestLogIf` to `test_logging_utils.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `Logging guide` be split into smaller, more focused modules?**
  _Cohesion score 0.0666049953746531 - nodes in this community are weakly interconnected._
- **Why does `TestArgParseRangeAction` connect `TestArgParseRangeAction` to `pathlib`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Legacy core_utils names in time examples` and `Utility module documentation catalog`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._