"""Release entry-point checks using a disposable repository."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _run(
    repo: Path, *args: str, prefix: str = ""
) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT.parent)
    for key in ("ENV_NAME", "CONDA_PREFIX", "VIRTUAL_ENV"):
        env.pop(key, None)
    if prefix:
        env["VIRTUAL_ENV"] = prefix
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
    script = (
        ["cmd", "/c", "release.bat"]
        if os.name == "nt"
        else ["bash", "release.sh"]
    )
    return subprocess.run(
        [*script, *args],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Copy the scripts, with no user's tags or publishing configuration."""
    for name in ("release.bat", "release.sh", "tools/release_context.py"):
        dest = tmp_path / name
        dest.parent.mkdir(exist_ok=True)
        shutil.copy(ROOT / name, dest)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    return tmp_path


def test_help_without_activation(repo: Path) -> None:
    """Help must not require an environment."""
    assert _run(repo, "--help").returncode == 0


def test_invalid_environment(repo: Path) -> None:
    """A missing or stale activation fails before tagging or cleanup."""
    for prefix in ("", str(repo / "missing")):
        result = _run(repo, "build-pip", "--tag", "--any-branch", prefix=prefix)
        assert result.returncode != 0
        assert "Activate" in result.stderr


def test_failed_tag_lookup(repo: Path) -> None:
    """A failed lookup cannot become an annotated tag."""

    def git(*args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=repo, text=True)

    git("add", ".")
    git(
        "-c",
        "user.name=Tests",
        "-c",
        "user.email=test@example.org",
        "commit",
        "-qm",
        "Initial commit",
    )
    result = _run(repo, "build-pip", "--tag", "--any-branch", prefix=sys.prefix)
    assert result.returncode != 0
    assert "No previous tag found" in result.stderr
    assert "not a valid tag name" not in result.stderr
    assert not git("tag")
