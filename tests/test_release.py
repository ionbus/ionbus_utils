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
    env.pop("PYTHONPATH", None)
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
    for name in ("release.bat", "release.sh", "pyproject.toml"):
        dest = tmp_path / name
        dest.parent.mkdir(exist_ok=True)
        shutil.copy(ROOT / name, dest)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "initial",
        ],
        cwd=tmp_path,
        check=True,
    )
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

    result = _run(repo, "build-pip", "--tag", "--any-branch", prefix=sys.prefix)
    assert result.returncode != 0
    assert "First release requires --tag --version" in result.stderr
    assert "not a valid tag name" not in result.stderr
    assert not git("tag")


def test_release_preview(repo: Path) -> None:
    """Preview the Utils wheel without creating a tag."""
    subprocess.run(["git", "tag", "1.4.0.1"], cwd=repo, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "--allow-empty",
            "-qm",
            "Switch to shared tooling #minor",
        ],
        cwd=repo,
        check=True,
    )
    result = _run(
        repo,
        "build-pip",
        "--tag",
        "--any-branch",
        "--dry-run",
        prefix=sys.prefix,
    )
    assert result.returncode == 0, result.stderr
    assert "IONBUS_BUILD_VERSION_IONBUS_UTILS=1.5.0.0" in result.stdout
    assert "ionbus_utils-1.5.0.0-py3-none-any.whl" in result.stdout
    assert (
        subprocess.check_output(["git", "tag"], cwd=repo, text=True).strip()
        == "1.4.0.1"
    )
    assert not (repo / "dist").exists()
