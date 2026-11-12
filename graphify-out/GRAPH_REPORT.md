# Graph Report - ionbus_utils  (2026-09-27)

## Corpus Check
- 72 files · ~52,308 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1842 nodes · 2783 edges · 120 communities (101 shown, 19 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 383 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Package Skill Contracts
- Documented Time and Identifiers
- Git Repository Operations
- Time Scheduling and Zones
- DataFrame Transformations
- DataFrame Utility Tests
- Authentication Credential Retrieval
- Authentication File Creation
- File Times and Logfiles
- In Memory Caching
- Package Usage and Concurrency
- File Touch Operations
- Disk Cache Loading
- Agent Skill Installation
- Skill Installer Tests
- Dictionary Attribute Objects
- Exception Formatting and Logging
- Test Imports and Bootstrap
- Integer Base Conversion
- YAML Tree Lifecycle
- Date and Time Tests
- Conditional Severity Logging
- YAML Defaults and Serialization
- Subprocess Utility Tests
- Authentication Environment Parsing
- Date Conversion and Partitioning
- Shared Logging Imports
- File Hashing
- Date Conversion Tests
- YAML File Loading
- General Platform Helpers
- Numeric String Parsing
- Value Hashing
- Git Branch Workspace Creation
- Logger Configuration
- ISO Date String Tests
- Logging Registration and Warnings
- Packaged Guide Validation
- Enums and Compression
- Enumerate Objects
- Argument Count Validation
- YAML Thread Root Tracking
- Skill Installer Tests
- Platform Detection
- Test Files and Crypto Fixtures
- Date String Parsing
- User Name Lookup
- Sequence Type Detection
- String Enum Conversion
- Enumeration Key Operations
- JSON Comment Removal
- User Group Lookup
- Platform Detection
- Compact UUID Generation
- Cryptography Dependency Imports
- Username Cleanup
- Comma List Formatting
- Release Script Validation
- Command Execution
- Hierarchical YAML Value Lookup
- YAML Initialization Tests
- Byte String Conversion
- Generic Attribute Objects
- JSON String Loading
- Group Membership Lookup
- Package Build and Versioning
- Month Start Calculation
- Month End Calculation
- ISO Date Normalization
- Comma and Semicolon Splitting
- Leading Underscore Removal
- Newline Splitting
- YAML Parent Child Relationships
- Named Tuple Conversion
- Git Branch Workspace Creation
- Whitespace Regex Replacement
- Enumeration Value Validation
- Comma String Conversion
- JSON File Loading
- Multiline Comma Formatting
- Recursive Dictionary Key Normalization
- Timestamped Unique Identifiers
- Next Month Calculation
- Warn Once Behavior
- Notice Logging Registration
- Word Character Filtering
- Digit Filtering
- CLI Parser Dependencies
- General Platform Helpers
- Git Branch Workspace Creation
- Skill Installer Tests
- String Enum Compatibility
- Subprocess Utility Tests
- Log Level Configuration
- Logging Configuration Exceptions
- YAML String Factories
- Git Branch Workspace Creation
- YAML Tree Lifecycle
- Conditional Debug Logging
- Conditional Info Logging
- Conditional Notice Logging
- YAML Package Exports
- Test Package Metadata
- Enumeration Key Validation Tests
- Enumeration Value Validation Tests
- Enumeration Value Collection Tests
- Enumeration Iteration Tests
- Enumeration Callable Lookup Tests
- Enumeration String Representation Tests
- Enumeration Attribute Error Tests
- Enumeration String Initialization Tests
- Enumeration List Initialization Tests
- Enumeration Dictionary Initialization Tests
- Enumeration Integer Mode Tests
- Enumeration Bitflag Mode Tests
- Enumeration Key Value Tests
- Enumeration Integer Value Tests
- Enumeration Prefix Value Tests
- Package Metadata
- Packaged Guide Validation

## God Nodes (most connected - your core abstractions)
1. `Enumerate` - 36 edges
2. `TestEnumerate` - 25 edges
3. `PDYaml` - 23 edges
4. `Package-owned agent skill mechanism` - 21 edges
5. `int_to_base()` - 20 edges
6. `to_date()` - 18 edges
7. `DictClass` - 17 edges
8. `Review of commit 9c0fc74 with superseding corrections` - 17 edges
9. `package_factory()` - 16 edges
10. `to_date_isoformat()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Legacy core_utils names in time examples` --conceptually_related_to--> `Utility module documentation catalog`  [AMBIGUOUS]
  time_utils.md → README.md
- `Concise utility module overview` --semantically_similar_to--> `Utility module documentation catalog`  [INFERRED] [semantically similar]
  README_PIP.md → README.md
- `Conda runtime dependencies` --semantically_similar_to--> `Pip runtime dependency constraints`  [INFERRED] [semantically similar]
  conda-recipe/meta.yaml → requirements.txt
- `Conda conditional Python backports` --semantically_similar_to--> `Pip conditional Python backports`  [INFERRED] [semantically similar]
  conda-recipe/meta.yaml → requirements.txt
- `Date-named compressed pickle cache` --semantically_similar_to--> `gzip_file documented contract`  [INFERRED] [semantically similar]
  cache_utils.md → file_utils.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Real generated build inputs support wheel and sdist Graphify exclusion assertions** — claude_feedback_generated_exclusion_inputs, claude_feedback_wheel_exclusions, claude_feedback_sdist_exclusions, claude_feedback_historical_empty_fixture [EXTRACTED 1.00]
- **One-package deployment requires an importable target, explicit platform/scope and version-aware stub** — readme_agent_skills_shared_installer, readme_agent_skills_import_target, readme_agent_skills_explicit_scope, readme_agent_skills_platform_destinations, readme_agent_skills_thin_stub [EXTRACTED 1.00]
- **Time and identity conventions in persisted operational artifacts** — cache_utils_dated_pickle_cache, file_utils_logfile_name_contract, time_utils_timezone_contract [INFERRED 0.75]
- **PDYaml typed credentials and hierarchical configuration** — crypto_utils_readme_typed_credentials, yaml_utils_readme_pdyaml, yaml_utils_readme_hierarchical_lookup, yaml_utils_readme_tree_initialization, readme_ai_pdyaml_defaults [INFERRED 0.85]
- **Resource contract, write safety and artifact verification** — agent_project_setup_import_package_contract, readme_agent_skills_preflight, readme_agent_skills_atomic_writes, aps_todo_artifact_checks, aps_todo_windows_validation [INFERRED 0.95]

## Communities (120 total, 19 thin omitted)

### Community 0 - "Package Skill Contracts"
Cohesion: 0.05
Nodes (73): Canonical README and agent filenames, Deterministic thin SKILL.md stub, Agent Setup for Ionbus-Style Python Libraries, Separate human, agent-usage and repository guidance, Required scope and platform selection, Separate adaptation template with deferred fallback, Graphify local stdio MCP, Import-package resource contract (+65 more)

### Community 1 - "Documented Time and Identifiers"
Cohesion: 0.05
Nodes (60): cache_filename documented contract, Cache mutable-value copy isolation, Date-named compressed pickle cache, Cache utilities guide, InMemoryCache documented contract, get_latest_cache_filename documented contract, load_cache documented contract, Cache OpsGenie error alerting (+52 more)

### Community 2 - "Git Repository Operations"
Cohesion: 0.05
Nodes (54): main(), Namespace, all_submodule_status(), auto_generate_tag(), BadStages, _get_branch(), get_current_branch(), get_git_command_output() (+46 more)

### Community 3 - "Time Scheduling and Zones"
Cohesion: 0.06
Nodes (43): datetime64, queue, time, datetime_from_date_and_time(), datetime_from_time_and_date_start_time(), ensure_time(), ensure_timezone(), ensure_timezone_or_none() (+35 more)

### Community 4 - "DataFrame Transformations"
Cohesion: 0.06
Nodes (44): DataFrame, filter_string_rep_of_dict(), filter_string_rep_of_list(), Pattern, Regex filtering of string representation of list. Parameters: * the_list -…, Regex filtering of dictionary using string representation of keys. See…, add_and_remove_from_frame(), create_rolled_up_frame() (+36 more)

### Community 5 - "DataFrame Utility Tests"
Cohesion: 0.04
Nodes (39): ionbus_utils - A collection of Python utilities for common development tasks.…, ionbus_utils, ionbus_utils_version, numpy, Tests for pandas_utils module., create_rolled_up_frame produces expected totals., Rows are replaced/removed appropriately., Rows present in new_frame are filtered out of orig_frame. (+31 more)

### Community 6 - "Authentication Credential Retrieval"
Cohesion: 0.06
Nodes (33): AESGCM, get_auth_credentials(), get_auth_credentials_pdyaml(), T, Returns the credentials for the given name as a PDYaml object. This is a…, Returns the credentials for the given name. If name is not specified, then the…, decrypt_password(), encrypt_password() (+25 more)

### Community 7 - "Authentication File Creation"
Cohesion: 0.05
Nodes (33): create_auth_file(), Namespace, Creates a auth file with the given data., Updates a auth file with the given data., Creates an auth config file from command line options and keyboard input., update_auth_file(), update_auth_from_command_line(), generate_key() (+25 more)

### Community 8 - "File Times and Logfiles"
Cohesion: 0.06
Nodes (29): file_modify_time(), get_logfile_name(), gzip_file(), datetime, Gives name of log file to write to. Will gzip old log files if requested, Returns last modify datetime if file exists, otherwise returns None. Returns…, Gzips given file. By default, the original file is removed. unlink_orig: when…, Tests for gzip_file function. (+21 more)

### Community 9 - "In Memory Caching"
Cohesion: 0.09
Nodes (23): InMemoryCache, Any, Gets multiple requested items, Gets state dictionary, Pushes many pieces of data into cache. If prefix_keys are given, should be…, puts multiple state items. Returns autogen_key, In memory cache singleton class, Designed to convert * args into a single list. For args, it expects one of the… (+15 more)

### Community 10 - "Package Usage and Concurrency"
Cohesion: 0.07
Nodes (39): Encrypted authentication YAML creation, Named credential file registry with custom env_name, Crypto utilities and authentication management, Named AES-GCM keys in IBU_AESGCM, Credentials returned as a PDYaml subclass, Windows setx requires new process environments, Generate, create and push an annotated tag, Git command output and batch execution (+31 more)

### Community 11 - "File Touch Operations"
Cohesion: 0.06
Nodes (28): get_module_filepath(), get_module_name(), move_single_file(), Path, PathLike, Updates modify time of file 'path'. will create if necessary, but otherwise…, Returns absolute pathname of file passed in, Returns module name of the filename passed in. If nothing passed in, the module… (+20 more)

### Community 12 - "Disk Cache Loading"
Cohesion: 0.08
Nodes (28): cache_filename(), get_latest_cache_filename(), load_cache(), date, datetime, Timestamp, TimeType, Module to help with both in memory and on disk caching (+20 more)

### Community 13 - "Agent Skill Installation"
Cohesion: 0.12
Nodes (31): _apply_installation(), destination(), generate_skill(), install(), Installation, main(), _preflight(), Path (+23 more)

### Community 14 - "Skill Installer Tests"
Cohesion: 0.10
Nodes (24): generate_stub(), Copy-and-adapt outline for a package-owned agent skill mechanism. This is a…, Example resource access; validate inputs when adapting this template., Example stub using your own validated reader module name., read_guide(), importlib, parametrize, package_factory() (+16 more)

### Community 15 - "Dictionary Attribute Objects"
Cohesion: 0.09
Nodes (15): dict, DictClass, Any, A generic class built off of a dictionary., returns shallow copy of self, Test DictClass inherits dict methods., Tests for DictClass class., Test initializing from dictionary. (+7 more)

### Community 16 - "Exception Formatting and Logging"
Cohesion: 0.09
Nodes (20): Exception, exception_to_string(), log_exception(), Converts exception to a string, Test with different stack level., Tests for exception_to_string function., Test returns a string., Test result contains exception type. (+12 more)

### Community 17 - "Test Imports and Bootstrap"
Cohesion: 0.10
Nodes (21): base64, Cryptography utilities, cryptography_hazmat_primitives_ciphers_aead, ArgumentParser, Automatically generates and tags release., setup_args(), ionbus_utils_enumerate, ionbus_utils_exceptions (+13 more)

### Community 18 - "Integer Base Conversion"
Cohesion: 0.11
Nodes (15): int_to_base(), Converts non-negative integer to string requested base. NOTE: bases bigger than…, Test that minimum_width pads with zeros on the left., Test that minimum_width pads with a custom pad_char., Test that minimum_width=None (default) applies no padding., Tests for int_to_base function., Test conversion to base 10., Test conversion to base 2 (binary). (+7 more)

### Community 19 - "YAML Tree Lifecycle"
Cohesion: 0.11
Nodes (14): BaseModel, model_validator, PDYaml, T, Call tree_init() on all PDYaml children, followed by their children's tree_init…, Called after the entire tree has been constructed and parent links are set.…, Internal method to run tree_init once per instance. Prevents duplicate calls…, Manually trigger tree_init on this object and all children. NOTE: This method… (+6 more)

### Community 20 - "Date and Time Tests"
Cohesion: 0.09
Nodes (21): datetime, pandas, pytest, Tests for date_utils.py module., Tests for time_utils module., ensure_time handles strings and minute counts., Numeric with timedelta_number_unit is relative to now., Combines date and time respecting timezone optionality. (+13 more)

### Community 21 - "Conditional Severity Logging"
Cohesion: 0.11
Nodes (16): log_critical_if(), log_error_if(), log_if(), log_warning_if(), Logs a message, if verbosity contains at least one flag bit set by "flags"…, log_ifs at the WARNING level., log_ifs at the ERROR level., log_ifs at the CRITICAL level. (+8 more)

### Community 22 - "YAML Defaults and Serialization"
Cohesion: 0.11
Nodes (14): Simple config for testing., Tests for serialization methods., Test model_dump returns dict., Test model_dump_json returns JSON string., Test model_dump_yaml returns YAML string., Test parent is excluded from serialization., Tests for basic PDYaml functionality., Test automatic name generation. (+6 more)

### Community 23 - "Subprocess Utility Tests"
Cohesion: 0.10
Nodes (19): get_repo_name(), Extract repository name from a git remote URL., ionbus_utils_git_utils_deploy, Tests for git_utils modules with external calls mocked., Repository name extraction works for common URL formats., Branch names are sanitized for filesystem usage., git_branch_locations returns None when not a git repo., git_branch_locations parses worktree output. (+11 more)

### Community 24 - "Authentication Environment Parsing"
Cohesion: 0.13
Nodes (14): add_auth_yaml_file(), get_auth_dictionary(), Adds the given YAML file to the environment variable IBU_AUTH. If the…, Returns the credentials dictionary from the environment variable. Raises…, Tests for get_auth_dictionary function., Test raises when environment variable not set., Test returns empty dict when empty_dict_on_failure=True., Test parses environment variable correctly. (+6 more)

### Community 25 - "Date Conversion and Partitioning"
Cohesion: 0.22
Nodes (19): date_partition_range(), date_partition_value(), ensure_date_is_iso_string(), first_day_of_month(), first_day_of_next_month(), last_day_of_month(), date, datetime (+11 more)

### Community 26 - "Shared Logging Imports"
Cohesion: 0.11
Nodes (16): Utilities for working with exceptions, format_size(), Format a byte count as a human-readable string. Args: size_bytes: Number of…, getpass, glob, Group membership utilities., grp, hashlib (+8 more)

### Community 27 - "File Hashing"
Cohesion: 0.14
Nodes (12): get_file_hash(), Returns file hexadecimal hash (blake2b if use_md5 is false, else md5), Tests for get_file_hash function., Test returns hexadecimal string., Test uses blake2b by default., Test uses MD5 when requested., Test same content produces same hash., Test different content produces different hash. (+4 more)

### Community 28 - "Date Conversion Tests"
Cohesion: 0.10
Nodes (11): Test raises for empty string when None is disallowed., Tests for to_date function., Test converting date object., Test converting datetime object., Test converting pandas Timestamp., Test converting string., Test converting string with None disallowed., Test returns None for None input. (+3 more)

### Community 29 - "YAML File Loading"
Cohesion: 0.10
Nodes (16): ChildConfig, DefaultValuesConfig, ParentConfig, Tests for yaml_utils module (PDYaml)., Tests for from_yaml_file factory method., Test loading from YAML file., Child config for testing parent-child relationships., Tests for create factory method. (+8 more)

### Community 30 - "General Platform Helpers"
Cohesion: 0.12
Nodes (17): collections, contextlib, copy, get_https_cert_filename(), open_using(), package_version_tuple(), Converts python package version into tuple of integers, Function that returns either open or gzip open based on filename ending. To be… (+9 more)

### Community 31 - "Numeric String Parsing"
Cohesion: 0.15
Nodes (11): convert_string_to_float(), Converts a string into a float. * Commas are removed * k (1e3), MM (1e6), and…, Tests for convert_string_to_float function., Test converting simple number., Test removing commas., Test handling k suffix., Test handling MM suffix., Test handling B suffix. (+3 more)

### Community 32 - "Value Hashing"
Cohesion: 0.15
Nodes (11): get_value_hash(), Returns value hash for strings or bytes. Uses blake2b unless use_md5 is True.…, Tests for get_value_hash function., Test default string hash uses blake2b hex., Test UTF-8 string bytes produce the same hash., Test MD5 value hashing., Test base36 value hash output., Test base62 value hash output. (+3 more)

### Community 33 - "Git Branch Workspace Creation"
Cohesion: 0.25
Nodes (17): _clean_branch_name(), create_new_repo(), _finish_new_branch_setup(), get_base_and_info(), main_deploy_func(), pull_latest(), Namespace, Path (+9 more)

### Community 34 - "Logger Configuration"
Cohesion: 0.14
Nodes (12): Logger, get_logger(), Sets format for the default logger, setup_logger_format(), Tests for logger setup functions., Test that get_logger returns a Logger instance., Test that the default logger is available., Test setup_logger_format returns a Logger. (+4 more)

### Community 35 - "ISO Date String Tests"
Cohesion: 0.11
Nodes (10): Tests for to_date_isoformat function., Test returns ISO format string., Test returns format without symbols., Test returns ISO format when None is disallowed., Test returns compact format when None is disallowed., Test converts datetime to date isoformat., Test returns None for None input., Test raises for None when None is disallowed. (+2 more)

### Community 36 - "Logging Registration and Warnings"
Cohesion: 0.19
Nodes (16): add_log_file(), BadLogConfigError, _ensure_notice_level(), _get_log_level_int(), _get_log_level_str(), _notice(), Provide easy logging., Attach a file handler/sink to the module logger using its current format.… (+8 more)

### Community 37 - "Packaged Guide Validation"
Cohesion: 0.14
Nodes (10): Utilities for converting integers to different bases, fixture, os, sys, tarfile, built_artifacts(), Inspect actual distributions and import resources from a built wheel., Tests for base_utils.py module. (+2 more)

### Community 38 - "Enums and Compression"
Cohesion: 0.13
Nodes (13): compress_and_encode_as_base64(), decompress_and_decode_from_base64(), Compresses a string using gzip and encodes it with base64. Returns The…, Decompresses a base64-encoded string that was compressed with gzip. Returns The…, Tests for general.py module., Tests for compress_and_encode_as_base64 function., Test compresses and encodes string., Tests for decompress_and_decode_from_base64 function. (+5 more)

### Community 39 - "Enumerate Objects"
Cohesion: 0.12
Nodes (9): Test value_to_key method., Test keys method returns list of keys., Test that enum values cannot be modified., Test that duplicate names raise an error., Tests for the Enumerate class., Test enum with prefix., Test enum with integer values and offset., Test enum where value equals name. (+1 more)

### Community 40 - "Argument Count Validation"
Cohesion: 0.12
Nodes (9): Tests for ArgParseRangeAction class., Test accepts arguments within range., Test accepts minimum number of arguments., Test accepts maximum number of arguments., Test rejects too few arguments., Test rejects too many arguments., Test min_args=0 allows empty list., Test no max_args allows unlimited. (+1 more)

### Community 41 - "YAML Thread Root Tracking"
Cohesion: 0.15
Nodes (12): pydantic, threading, urllib_parse, urllib_request, yaml, _get_root(), PDYaml - A Pydantic BaseModel extension with YAML support and hierarchical…, Called after model initialization. Only the root object of a tree construction… (+4 more)

### Community 42 - "Skill Installer Tests"
Cohesion: 0.19
Nodes (9): base_to_int(), Converts string base representation back to integer, Tests for base_to_int function., Test conversion from base 10., Test that surrounding whitespace is stripped., Test conversion from base 2., Test conversion from base 16., Test that invalid base raises error. (+1 more)

### Community 43 - "Platform Detection"
Cohesion: 0.15
Nodes (11): is_mac(), is_windows(), is_wsl(), Returns true if windows else false (linux), Returns true if running in WSL (Windows Subsystem for Linux), Returns true if running on macOS, Tests for platform detection functions., Test is_windows returns boolean. (+3 more)

### Community 44 - "Test Files and Crypto Fixtures"
Cohesion: 0.21
Nodes (13): collections_abc, MonkeyPatch, auth_env(), crypto_key_env(), fixture, Path, Shared pytest fixtures for ionbus_utils tests., Create a temporary directory for tests. (+5 more)

### Community 45 - "Date String Parsing"
Cohesion: 0.19
Nodes (9): Converts a string of format yyyyy-mm-dd to a date object. All punctuation/non…, yyyymmdd_to_date(), Tests for yyyymmdd_to_date function., Test parsing YYYY-MM-DD format., Test parsing YYYYMMDD format., Test parsing format with slashes., Test returns None for empty string., Test returns None for None input. (+1 more)

### Community 46 - "User Name Lookup"
Cohesion: 0.18
Nodes (10): get_user_email(), Returns current user email address. Returns empty string if no user is found, get_user_name(), Returns current users username. On a container, this may return None, Tests for get_user_name function., Test returns string or None., Test returns uppercase by default., Test returns lowercase when upper_case=False. (+2 more)

### Community 47 - "Sequence Type Detection"
Cohesion: 0.19
Nodes (9): is_non_string_sequence(), Returns true if it is a sequence (including dictionary keys) that is NOT a…, Tests for is_non_string_sequence function., Test returns True for list., Test returns True for tuple., Test returns False for string., Test returns False for bytes., Test returns True for dict keys. (+1 more)

### Community 48 - "String Enum Conversion"
Cohesion: 0.19
Nodes (9): Enum, Given enum class and a string, will return value for enum where label matches…, string_to_enum_value(), Tests for string_to_enum_value function., Test finds enum by name., Test case insensitive matching., Test returns None if not found., Test throws if not found and throw_if_not_found=True. (+1 more)

### Community 49 - "Enumeration Key Operations"
Cohesion: 0.17
Nodes (6): Enumerate, Returns true if this value is a valid enum key, Returns copy of valid keys, returns copy of values, This only gets called for undefined attributes. So this function won't usually…, Similar to C++'s 'enum', but with a few extra toys. Takes a string with spaces…

### Community 50 - "JSON Comment Removal"
Cohesion: 0.19
Nodes (8): Removes comments and trailing commas from JSON string, remove_comments(), Tests for remove_comments function., Test removing // comments., Test removing /* */ comments., Test removing trailing commas., Test preserves strings with comment-like content., TestRemoveComments

### Community 51 - "User Group Lookup"
Cohesion: 0.19
Nodes (9): get_groups_for_user(), _get_uid_for_username_linux_only(), Returns the groups a user is a member of. Returns empty list if user does not…, Gets uid for username. Only works on linux., Test that group names are strings., Tests for get_groups_for_user function., Test nonexistent user returns empty list., Test current user has at least one group. (+1 more)

### Community 52 - "Platform Detection"
Cohesion: 0.17
Nodes (10): kill_proc(), popen(), proc_still_running(), Tries to kill process. Returns True if successful, Returns true if process is still running, A class to hole a subprocess Popen object that works both on linux and windows.…, Tries to kill subprocess, checks whether or not process is running. Copies stdout/stderr if appropriate.… (+2 more)

### Community 53 - "Compact UUID Generation"
Cohesion: 0.21
Nodes (8): Returns a UUID encoded in the specified base (default is 62). This is (almost)…, uuid_baseN(), Tests for uuid_baseN function., Test UUID generation in base 62., Test that generated UUIDs are unique., Test UUID generation in base 64., Test that different bases produce different length strings., TestUuidBaseN

### Community 54 - "Cryptography Dependency Imports"
Cohesion: 0.20
Nodes (9): ArgumentParser, Utilities for creating and updating authentication files., Create an argument parser. Should always have at least --debug option, setup_args(), ionbus_utils_crypto_utils_auth_utils, ionbus_utils_crypto_utils_crypto_utils, ionbus_utils_yaml_utils, json (+1 more)

### Community 55 - "Username Cleanup"
Cohesion: 0.21
Nodes (8): cleanup_username(), Extracts user name from email, Tests for cleanup_username function., Test removes email domain., Test lowercases result., Test returns empty for None., Test returns empty for empty string., TestCleanupUsername

### Community 56 - "Comma List Formatting"
Cohesion: 0.23
Nodes (7): comma_join_list(), Returns a string representing the list using English syntax. Examples: [] -> ""…, Tests for comma_join_list function., Test empty list returns empty string., Test two items with 'and'., Test three items with Oxford comma., TestCommaJoinList

### Community 57 - "Release Script Validation"
Cohesion: 0.26
Nodes (7): ensure_release_context(), get_next_tag_name(), maybe_tag_release(), release.sh script, usage(), verify_clean_tree(), verify_head_tag()

### Community 58 - "Command Execution"
Cohesion: 0.18
Nodes (11): signal, get_child_pids_linux(), get_command_output(), get_command_output_as_string(), Any, CompletedProcess, Handles windows/linux subprocess differences, # TODO: Implement checking of successful (+3 more)

### Community 59 - "Hierarchical YAML Value Lookup"
Cohesion: 0.17
Nodes (7): Tests for hierarchical get_value lookup., Test returns own value if present., Test returns default when value not found., Test searches up parent chain., Test uses default_values member for lookup., Test own value takes precedence over parent., TestGetValue

### Community 60 - "YAML Initialization Tests"
Cohesion: 0.18
Nodes (7): Tests for tree_init functionality., Test tree_init is called after construction., Test tree_init is called when loading from YAML., Test tree_init is called on nested children., Config for testing tree_init., TestTreeInit, TreeInitConfig

### Community 61 - "Byte String Conversion"
Cohesion: 0.24
Nodes (7): as_string(), If string_or_bytes is bytes, will convert to string., Tests for as_string function., Test returns string unchanged., Test converts bytes to string., Test strips whitespace from bytes., TestAsString

### Community 62 - "Generic Attribute Objects"
Cohesion: 0.27
Nodes (7): GenObject, Very general class to create a dummy object, Tests for GenObject class., Test creating empty GenObject., Test setting attributes dynamically., Test attributes persist after setting., TestGenObject

### Community 63 - "JSON String Loading"
Cohesion: 0.24
Nodes (7): load_json_string(), Reads json from string 'contents' dealing with both comments and trailing commas, Tests for load_json_string function., Test loading valid JSON., Test loading JSON with comments., Test loading JSON with trailing comma., TestLoadJsonString

### Community 64 - "Group Membership Lookup"
Cohesion: 0.24
Nodes (7): get_group_members(), Get the members of a group. Returns empty list if group does not exist., skipif, Tests for get_group_members function., Test nonexistent group returns empty list., Test with an existing Unix group., TestGetGroupMembers

### Community 65 - "Package Build and Versioning"
Cohesion: 0.22
Nodes (9): get_release_tag(), used to package ionbus_utils, Return the exact release tag from env/git, or None if unavailable., Write the package runtime version source., Read the package runtime version source., read_version_file(), write_version_file(), setuptools (+1 more)

### Community 66 - "Month Start Calculation"
Cohesion: 0.20
Nodes (6): Tests for first_day_of_month function., Test returns first day of month., Test when input is already first day., Test with datetime input., Test with string input., TestFirstDayOfMonth

### Community 67 - "Month End Calculation"
Cohesion: 0.20
Nodes (6): Tests for last_day_of_month function., Test returns last day for 31-day month., Test returns last day for 30-day month., Test February in leap year., Test February in non-leap year., TestLastDayOfMonth

### Community 68 - "ISO Date Normalization"
Cohesion: 0.20
Nodes (6): Tests for ensure_date_is_iso_string function., Test converts date to ISO string., Test converts datetime to ISO string., Test converts Timestamp to ISO string., Test returns None for None input., TestEnsureDateIsIsoString

### Community 69 - "Comma and Semicolon Splitting"
Cohesion: 0.20
Nodes (6): Test splitting without surrounding spaces., Tests for COMMA_SEMI_RE pattern., Test splitting on commas., Test splitting on semicolons., Test splitting on mixed separators., TestCommaSemiRe

### Community 70 - "Leading Underscore Removal"
Cohesion: 0.20
Nodes (6): Tests for LEADING_UNDER_RE pattern., Test removing single leading underscore., Test removes only the first underscore., Test text without leading underscore., Test underscore in middle is not removed., TestLeadingUnderRe

### Community 71 - "Newline Splitting"
Cohesion: 0.20
Nodes (6): Tests for NEWLINE_RE pattern., Test splitting on Unix newlines., Test splitting on Windows newlines., Test splitting on mixed newlines., Test text without newlines., TestNewlineRe

### Community 72 - "YAML Parent Child Relationships"
Cohesion: 0.20
Nodes (6): Tests for automatic parent-child relationships., Test parent is set for singleton child., Test parent is set for children in list., Test parent is set for children in dict., Test dictionary keys override child names., TestParentChildRelationships

### Community 73 - "Named Tuple Conversion"
Cohesion: 0.25
Nodes (7): dict_to_namedtuple(), Converts dictionary into named tuple. Warning: If values of dictionary are not…, namedtuple, Tests for dict_to_namedtuple function., Test converts dict to namedtuple., Test with custom name., TestDictToNamedtuple

### Community 74 - "Git Branch Workspace Creation"
Cohesion: 0.25
Nodes (7): PathLike, Context manager to temporarily change directory. Note: There is no concern…, temporarily_change_dir(), Tests for temporarily_change_dir context manager., Test changes directory temporarily., Test restores directory on exception., TestTemporarilyChangeDir

### Community 75 - "Whitespace Regex Replacement"
Cohesion: 0.22
Nodes (5): Tests for SPACE_RE pattern., Test replacing single spaces., Test replacing multiple consecutive spaces., Test replacing mixed whitespace., TestSpaceRe

### Community 76 - "Enumeration Value Validation"
Cohesion: 0.25
Nodes (4): Any, Returns the key (if it exists) for a given enum value, Lets me set internal values, but throws an error if any of the enum values are…, Returns true if this value is a valid enum value

### Community 77 - "Comma String Conversion"
Cohesion: 0.29
Nodes (6): list_to_comma_string(), Converts list to string. Uses quote character if provided, Tests for list_to_comma_string function., Test joins with comma., Test with quote character., TestListToCommaString

### Community 78 - "JSON File Loading"
Cohesion: 0.25
Nodes (7): load_class_from_file(), load_json(), Any, Path, Dynamically load a class from a Python file. Useful for plugin systems where…, Reads json from filename, dealing with both comments and trailing commas, Test loading JSON from file.

### Community 79 - "Multiline Comma Formatting"
Cohesion: 0.29
Nodes (6): multiline_comma_join(), Does a multiline comma join, Tests for multiline_comma_join function., Joins with newlines and spacing., Respects use_quotes flag., TestMultilineCommaJoin

### Community 80 - "Recursive Dictionary Key Normalization"
Cohesion: 0.29
Nodes (6): Input is nested dictionary with possible dictionary and other values. Any…, recursively_uppercase_dict_keys(), Tests for recursively_uppercase_dict_keys function., Test uppercases string keys., Test recursive uppercasing of nested dicts., TestRecursivelyUppercaseDictKeys

### Community 81 - "Timestamped Unique Identifiers"
Cohesion: 0.32
Nodes (5): Returns timestamped unique ID based on unique uuid, timestamped_unique_id(), Tests for timestamped_unique_id function., Test contains underscore separator., TestTimestampedUniqueId

### Community 82 - "Next Month Calculation"
Cohesion: 0.25
Nodes (5): Tests for first_day_of_next_month function., Test returns first day of next month., Test December rolls to January of next year., Test with datetime input., TestFirstDayOfNextMonth

### Community 83 - "Warn Once Behavior"
Cohesion: 0.25
Nodes (5): Tests for warn_once function., Test warn_once logs the first time., Test warn_once doesn't log same location+message twice., Test warn_once logs different messages., TestWarnOnce

### Community 84 - "Notice Logging Registration"
Cohesion: 0.25
Nodes (5): Tests for NOTICE level registration., Test NOTICE level has correct value., Test NOTICE level is registered., Test logger has notice method., TestNoticeLevelRegistered

### Community 85 - "Word Character Filtering"
Cohesion: 0.25
Nodes (5): Tests for NON_LETTER_LIKE_RE pattern., Test removing non-word characters., Test keeping letters and numbers., Test keeping underscores (part of \\w)., TestNonLetterLikeRe

### Community 86 - "Digit Filtering"
Cohesion: 0.25
Nodes (5): Tests for NON_DIGIT_RE pattern., Test removing letters., Test removing punctuation., Test keeping only digits., TestNonDigitRe

### Community 87 - "CLI Parser Dependencies"
Cohesion: 0.29
Nodes (5): argparse, ArgParseRangeAction, ArgumentParser, Namespace, An argparse action that requires a range of arguments in argparse. min_args…

### Community 88 - "General Platform Helpers"
Cohesion: 0.29
Nodes (5): backports_strenum, C++ style enum with more functionality than Python 3's enum. Also includes…, re, Contains useful regexes that get used lots of places, typing

### Community 89 - "Git Branch Workspace Creation"
Cohesion: 0.29
Nodes (6): deploy_arg_parser(), OneOrTwoAction, ArgumentParser, Sets the default branch from environment variable if it exists, Argument parser for git utilities, _setup_defaults()

### Community 90 - "Skill Installer Tests"
Cohesion: 0.33
Nodes (4): Tests for round-trip conversion., Test that int_to_base and base_to_int are inverses., Test round trip with large number., TestRoundTrip

### Community 91 - "String Enum Compatibility"
Cohesion: 0.33
Nodes (4): Tests for StrEnum import., Test that StrEnum is available., Test creating a StrEnum subclass., TestStrEnum

### Community 92 - "Subprocess Utility Tests"
Cohesion: 0.33
Nodes (5): run_many_git_commands returns True when all commands succeed., run_many_git_commands raises when throw_on_error=True and a command fails., test_run_many_git_commands_success(), fake_get(), test_run_many_git_commands_throws_on_error()

### Community 93 - "Log Level Configuration"
Cohesion: 0.33
Nodes (4): Tests for set_log_level function., Test setting log level with integer., Test setting log level with string., TestSetLogLevel

### Community 94 - "Logging Configuration Exceptions"
Cohesion: 0.33
Nodes (4): Tests for BadLogConfigError., Test BadLogConfigError is a RuntimeError., Test error message is preserved., TestBadLogConfigError

### Community 95 - "YAML String Factories"
Cohesion: 0.33
Nodes (4): Tests for from_yaml_string factory method., Test loading from YAML string., Test loading with explicit name., TestFromYamlString

### Community 96 - "Git Branch Workspace Creation"
Cohesion: 0.40
Nodes (3): Init file for git utils, main function for git utils, ionbus_utils_git_utils_base_git

### Community 97 - "YAML Tree Lifecycle"
Cohesion: 0.40
Nodes (3): Any, Get a value with hierarchical lookup. Lookup order: 1. Check if this object has…, Serialize the model to a YAML string. This is a convenience method that…

### Community 98 - "Conditional Debug Logging"
Cohesion: 0.50
Nodes (3): log_debug_if(), log_ifs at the DEBUG level., Test log_debug_if function.

### Community 99 - "Conditional Info Logging"
Cohesion: 0.50
Nodes (3): log_info_if(), log_ifs at the INFO level., Test log_info_if function.

### Community 100 - "Conditional Notice Logging"
Cohesion: 0.50
Nodes (3): log_notice_if(), log_ifs at the NOTICE level., Test log_notice_if function.

## Ambiguous Edges - Review These
- `Legacy core_utils names in time examples` → `Utility module documentation catalog`  [AMBIGUOUS]
  time_utils.md · relation: conceptually_related_to

## Knowledge Gaps
- **18 isolated node(s):** `ionbus-utils`, `Conda ionbus_utils import smoke test`, `log_exception usage contract`, `cache_filename documented contract`, `Regex-driven DataFrame column order` (+13 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 828 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `Legacy core_utils names in time examples` and `Utility module documentation catalog`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **Why does `Enumerate` connect `Enumeration Key Operations` to `Enumeration String Representation Tests`, `Enumerate Objects`, `Enumeration Key Validation Tests`, `Enumeration Value Validation Tests`, `Enumeration Iteration Tests`, `Enumeration Callable Lookup Tests`, `Enumeration Value Validation`, `Enumeration Attribute Error Tests`, `Enumeration String Initialization Tests`, `Enumeration List Initialization Tests`, `Enumeration Dictionary Initialization Tests`, `Enumeration Integer Mode Tests`, `Enumeration Bitflag Mode Tests`, `Enumeration Key Value Tests`, `Enumeration Integer Value Tests`, `Enumeration Prefix Value Tests`, `Enumeration Value Collection Tests`, `General Platform Helpers`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `TestEnumerate` connect `Enumerate Objects` to `Enumeration Key Validation Tests`, `Enumeration Value Validation Tests`, `Enumeration Value Collection Tests`, `Enumeration Iteration Tests`, `Enumeration Callable Lookup Tests`, `Enumeration String Representation Tests`, `Enumeration Attribute Error Tests`, `Enumeration String Initialization Tests`, `Enumeration List Initialization Tests`, `Enumeration Dictionary Initialization Tests`, `Test Imports and Bootstrap`, `Enumeration Bitflag Mode Tests`, `Enumeration Integer Mode Tests`, `Enumeration Key Operations`, `Enumeration Key Value Tests`, `Enumeration Integer Value Tests`, `Enumeration Prefix Value Tests`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `TestArgParseRangeAction` connect `Argument Count Validation` to `Test Imports and Bootstrap`, `CLI Parser Dependencies`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Enumerate` (e.g. with `TestEnumerate` and `.test_as_bit()`) actually correct?**
  _`Enumerate` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ionbus-utils`, `Conda ionbus_utils import smoke test`, `log_exception usage contract` to the rest of the system?**
  _18 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Package Skill Contracts` be split into smaller, more focused modules?**
  _Cohesion score 0.0502283105022831 - nodes in this community are weakly interconnected._
## Refresh validation

This incremental deep refresh used the Codex session; no external API was called. Host token usage is unavailable, so reported zeros are placeholders rather than measured zero usage. Exported graph endpoints are valid. Raw changed-file extraction diagnostics follow; these warnings limit confidence in unresolved dynamic relationships.

```text
[graphify] MultiDiGraph edge-collapse diagnostic
input: <in-memory>
input_stage: provided JSON (normal graph.json is post-build)
effective_directed: <direct-call>
nodes: 55
unverified_code_nodes: 0
raw_edges: 117
valid_candidate_edges: 109
missing_endpoint_edges: 0
dangling_endpoint_edges: 8
external_reference_edges: 0
self_loop_edges: 0
exact_duplicate_edges: 0
directed_unique_endpoint_pairs: 109
directed_same_endpoint_collapsed_edges: 0
undirected_unique_endpoint_pairs: 108
undirected_same_endpoint_collapsed_edges: 1
same_endpoint_group_count: 0
relation_variant_groups: 0
source_file_variant_groups: 0
source_location_variant_groups: 0
context_variant_groups: 0
post_build_graph_type: Graph
post_build_edges: 116
producer_suppression_sites: 12
producer_suppression_examples:
  - L1646 seen_ids arity=unknown
  - L2179 seen_ids arity=unknown
  - L2181 seen_doc_refs arity=unknown
  - L2551 seen_ids arity=unknown
  - L2698 seen_ids arity=unknown
  - L3424 seen_keys arity=unknown
  - L3593 seen_keys arity=unknown
  - L5669 seen_ids arity=unknown
note: normal graph.json is post-build; raw producer loss must be measured earlier.
```

### Previous refresh diagnostics


Incremental deep refresh used the Codex session for semantic extraction; no external API call was made. Token usage is unavailable from this host's agent tool; reported zeros are placeholders, not measured zero usage. AST extraction health warnings are recorded below; unresolved dynamic calls are not proven code relationships.

```text
[graphify] MultiDiGraph edge-collapse diagnostic
input: <in-memory>
input_stage: provided JSON (normal graph.json is post-build)
effective_directed: <direct-call>
nodes: 176
unverified_code_nodes: 0
raw_edges: 296
valid_candidate_edges: 261
missing_endpoint_edges: 0
dangling_endpoint_edges: 35
external_reference_edges: 0
self_loop_edges: 0
exact_duplicate_edges: 0
directed_unique_endpoint_pairs: 255
directed_same_endpoint_collapsed_edges: 6
undirected_unique_endpoint_pairs: 255
undirected_same_endpoint_collapsed_edges: 6
same_endpoint_group_count: 6
relation_variant_groups: 3
source_file_variant_groups: 0
source_location_variant_groups: 0
context_variant_groups: 3
post_build_graph_type: Graph
post_build_edges: 289
producer_suppression_sites: 12
producer_suppression_examples:
  - L1646 seen_ids arity=unknown
  - L2179 seen_ids arity=unknown
  - L2181 seen_doc_refs arity=unknown
  - L2551 seen_ids arity=unknown
  - L2698 seen_ids arity=unknown
  - L3424 seen_keys arity=unknown
  - L3593 seen_keys arity=unknown
  - L5669 seen_ids arity=unknown
examples:
  - agent_skill_destination -> agent_skill_py_path edges=2 relations=['references'] locations=['L147'] contexts=['parameter_type', 'return_type']
  - agent_skill_install -> agent_skill_installation edges=2 relations=['calls', 'references'] locations=['L224', 'L249'] contexts=['call', 'generic_arg']
  - tests_conftest_temp_file -> tests_conftest_py_path edges=2 relations=['references'] locations=['L24'] contexts=['parameter_type', 'return_type']
  - tests_conftest_auth_env -> tests_conftest_py_path edges=2 relations=['references'] locations=['L42'] contexts=['generic_arg', 'parameter_type']
  - tests_test_agent_skill_test_atomic_failure_preserves_existing_file -> tests_test_agent_skill_test_atomic_failure_preserves_existing_file_fail_replace edges=2 relations=['contains', 'indirect_call'] locations=['L223', 'L226'] contexts=['', 'argument']
note: normal graph.json is post-build; raw producer loss must be measured earlier.
```
