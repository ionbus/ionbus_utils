"""Package the repository root so it also works as a Git submodule."""

from __future__ import annotations

from ionbus_build.version import get_version
from setuptools import find_packages, setup

# Source lives at the repository root. Include only real subpackages;
# developer outputs, build directories, and tests are not runtime packages.
subpackages = find_packages(
    exclude=("tests", "tests.*", "build", "build.*", "dist", "dist.*")
)
packages = ["ionbus_utils"] + [f"ionbus_utils.{name}" for name in subpackages]
package_dirs = {"ionbus_utils": "."}

setup(
    script_name="setup.py",
    version=get_version(),
    packages=packages,
    package_dir=package_dirs,
    package_data={
        "": ["README*.md"],
        "ionbus_utils": [
            "resources/*.pem",
            "resources/*.pkl.gz",
            "RELEASING.md",
            "logging.md",
            "cache_utils.md",
            "file_utils.md",
            "pandas_utils.md",
            "subprocess_utils.md",
            "time_utils.md",
        ],
    },
    include_package_data=False,
)
