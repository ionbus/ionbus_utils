# Releasing IonBus Utils

Run `python -m pytest tests/ -q` and commit the release changes.
Use a commit subject marker such as `#minor` to select the increment.
The legacy `git_utils.auto_tag` command pushes all local
tags and is unnecessary for package releases.

For a new release, follow the [IonBus Build release guide](https://github.com/ionbus/ionbus_build/blob/main/README_RELEASE.md).
From the repository root on Python 3.11+, preview the release with
`ionbus-build release all --tag --push --dry-run`. When ready to build,
publish to Conda and PyPI, and push the release tag, run

```bash
ionbus-build release all --tag --push
```

IonBus Build pushes the branch before uploading the packages and pushes
the release tag after both uploads succeed.
See the shared guide for credentials, separate build and upload steps,
and recovery if a release is interrupted.

The shared tool passes `IONBUS_BUILD_VERSION_IONBUS_UTILS` to both builds.
The backend generates the Conda recipe from `pyproject.toml`. Source builds use
`get_version()` to read Git or the sdist metadata. Keep `_version.py` at
the repository root, ignored in Git and included in distributions.
