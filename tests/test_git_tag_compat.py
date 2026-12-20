"""Check compatibility with the historical Utils Git API."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path
from unittest.mock import call, patch

import pytest
from packaging.version import InvalidVersion

from ionbus_utils.git_utils import auto_generate_tag, auto_tag, get_latest_tag


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Tests",
            "-c",
            "user.email=test@example.invalid",
            *args,
        ],
        cwd=repo,
        check=True,
    )


def _history(repo: Path, previous: str, subject: str) -> None:
    _git(repo, "init", "-q")
    _git(repo, "commit", "--allow-empty", "-qm", "Initial")
    _git(repo, "tag", previous)
    _git(repo, "commit", "--allow-empty", "-qm", subject)


@pytest.mark.parametrize(
    ("previous", "subject", "expected"),
    [
        ("1.2.3.4", "Update #include", "1.2.4.0"),
        ("1.2.3.4", "Fix #bugfix #45", "1.2.3.5"),
        ("1.2.3rc2", "RC #major", "1.2.3rc3"),
        ("1.2.3rc2", "Release #Production", "1.2.3"),
        ("1.2.3a1", "Alpha", "1.2.3rc2"),
        ("1!2.0", "Update #Minor", "2.1"),
        ("v1.2.3", "Update", "1.2.4"),
        ("1.2.3.post1", "Update", "1.2.4"),
    ],
)
def test_legacy_tags(
    tmp_path: Path, previous: str, subject: str, expected: str
) -> None:
    """The original parser and prefix rules apply to existing calls."""
    _history(tmp_path, previous, subject)
    assert auto_generate_tag(str(tmp_path), num_prev_commits=0) == expected


@pytest.mark.parametrize(
    ("subject", "message"),
    [
        ("fixes #123 in parser", "Unknown tag #123 found"),
        ("Update #bugfix", "Version [1, 2, 3] is too short"),
        (
            "Update #rc #prod",
            (
                "Must not use both RELEASE_CANDIDATE and PRODUCTION modes at "
                "the same time."
            ),
        ),
    ],
)
def test_legacy_errors(tmp_path: Path, subject: str, message: str) -> None:
    """Retain the error type and text for legacy callers."""
    _history(tmp_path, "1.2.3", subject)
    with pytest.raises(RuntimeError) as error:
        auto_generate_tag(str(tmp_path))
    assert str(error.value) == message


def test_invalid_previous_tag(tmp_path: Path) -> None:
    """The packaging parser still raises InvalidVersion."""
    _history(tmp_path, "reviewed", "Update")
    with pytest.raises(InvalidVersion):
        auto_generate_tag(str(tmp_path))


def test_conflicting_markers(tmp_path: Path) -> None:
    """Conflicts should report both markers instead of an enum error."""
    assert get_latest_tag(str(tmp_path)) is None
    _history(tmp_path, "1.2.3.4", "Update #minor #bugfix")
    with pytest.raises(RuntimeError) as error:
        auto_generate_tag(str(tmp_path))
    assert "#minor" in str(error.value) and "#bugfix" in str(error.value)


def test_legacy_cli(tmp_path: Path) -> None:
    """Preview never writes, and the old push command stays unchanged."""
    _history(tmp_path, "1.2.3.4", "Update #minor")
    args = argparse.Namespace(repo_dir=str(tmp_path), name_only=True)
    with patch.object(auto_tag, "get_git_command_output") as command:
        command.return_value = subprocess.CompletedProcess([], 0, stderr="")
        auto_tag.main(args)
        command.assert_not_called()
        args.name_only = False
        auto_tag.main(args)
        assert command.call_args_list == [
            call('git tag -a 1.3.0.0 -m "auto-tag 1.3.0.0"', str(tmp_path)),
            call("git push --tags", str(tmp_path)),
        ]
