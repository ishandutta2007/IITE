"""Reject incomplete built distributions before they can be uploaded."""

import io
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

import pytest

from tests.scripts.test_version_policy import git, write

VALIDATOR = Path(__file__).resolve().parents[2] / "scripts/validate_release.py"


@pytest.fixture
def release(tmp_path: Path):
    repo = tmp_path / "project"
    repo.mkdir()
    git(repo, "init")
    files = {
        "pyproject.toml": '[project]\nname="Infinite-Intelligence-Token-Engine"\ndynamic=["version"]\n[project.scripts]\niite-server="iite.cli:serve"\n[project.gui-scripts]\niite-desktop="iite.desktop:launch"\n',
        "README.md": "readme",
        "LICENSE": "license",
        "scripts/update/iite-update": "#!/bin/sh\n",
        "scripts/update/iite-update.cmd": "@echo off\n",
        "scripts/build_macos_launcher.py": "# native build\n",
        "scripts/macos/launcher.m": "// launcher\n",
        "src/iite/__init__.py": "",
        "src/iite/cli.py": "",
        "src/iite/desktop.py": "",
        "src/iite/assets/icon.png": "icon",
        "src/iite/gateway/admin_static/index.html": "page",
    }
    for name, content in files.items():
        write(repo, name, content)
    git(repo, "add", ".")
    # Generated templates are deliberately absent from git ls-files.
    for architecture in ("arm64", "x86_64"):
        files[f"src/iite/assets/macos/iite-desktop-{architecture}"] = architecture
    metadata = "Name: Infinite-Intelligence-Token-Engine\nVersion: 1.2.3\n"
    wheel = {
        name.removeprefix("src/"): content
        for name, content in files.items()
        if name.startswith("src/")
    }
    for name in ("iite-update", "iite-update.cmd"):
        wheel[f"infinite_intelligence_token_engine-1.2.3.data/scripts/{name}"] = files[
            f"scripts/update/{name}"
        ]
    wheel["infinite_intelligence_token_engine-1.2.3.dist-info/METADATA"] = metadata
    wheel["infinite_intelligence_token_engine-1.2.3.dist-info/entry_points.txt"] = (
        "[console_scripts]\niite-server=iite.cli:serve\n"
        "[gui_scripts]\niite-desktop=iite.desktop:launch\n"
    )
    sdist = {
        f"infinite_intelligence_token_engine-1.2.3/{name}": body
        for name, body in files.items()
    }
    sdist["infinite_intelligence_token_engine-1.2.3/PKG-INFO"] = metadata
    return repo, wheel, sdist


def validate(release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path):
    repo, wheel, sdist = release
    dist = tmp_path / "built"
    dist.mkdir()
    (dist / ".gitignore").write_text("*")
    with zipfile.ZipFile(
        dist / "infinite_intelligence_token_engine-1.2.3-py3-none-any.whl", "w"
    ) as archive:
        for name, body in wheel.items():
            archive.writestr(name, body)
    with tarfile.open(
        dist / "infinite_intelligence_token_engine-1.2.3.tar.gz", "w:gz"
    ) as archive:
        for name, body in sdist.items():
            data = body.encode()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(dist), "--version", "1.2.3"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )


def test_complete_release_passes(
    release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path
) -> None:
    result = validate(release, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("archive", [1, 2])
@pytest.mark.parametrize(
    "suffix",
    [
        "assets/icon.png",
        "scripts/iite-update.cmd",
        "entry_points.txt",
        "METADATA",
        "assets/macos/iite-desktop-arm64",
        "assets/macos/iite-desktop-x86_64",
    ],
)
def test_missing_wheel_or_sdist_content_fails(
    release: tuple[Path, dict[str, str], dict[str, str]],
    tmp_path: Path,
    archive: int,
    suffix: str,
) -> None:
    if archive == 2:
        suffix = {
            "scripts/iite-update.cmd": "scripts/update/iite-update.cmd",
            "entry_points.txt": "pyproject.toml",
            "METADATA": "PKG-INFO",
        }.get(suffix, suffix)
    entries = release[1] if archive == 1 else release[2]
    missing = next(name for name in entries if name.endswith(suffix))
    del entries[missing]
    result = validate(release, tmp_path)
    assert result.returncode != 0
    assert "missing" in result.stdout.lower()


def test_wrong_version_or_entrypoint_fails(
    release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path
) -> None:
    release[1][
        "infinite_intelligence_token_engine-1.2.3.dist-info/entry_points.txt"
    ] = "[console_scripts]\niite-server=wrong:command\n"
    result = validate(release, tmp_path)
    assert result.returncode != 0
    assert "entry" in result.stdout.lower()


def test_mismatched_metadata_fails(
    release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path
) -> None:
    release[2]["infinite_intelligence_token_engine-1.2.3/PKG-INFO"] = (
        "Name: Infinite-Intelligence-Token-Engine\nVersion: 0.1.0\n"
    )
    result = validate(release, tmp_path)
    assert result.returncode != 0
    assert "metadata" in result.stdout.lower()


def test_mismatched_native_templates_fail(
    release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path
) -> None:
    release[1]["iite/assets/macos/iite-desktop-arm64"] = "different"
    result = validate(release, tmp_path)
    assert result.returncode != 0
    assert "template" in result.stdout.lower()


@pytest.mark.parametrize(
    "name", ["scripts/macos/launcher.m", "scripts/build_macos_launcher.py"]
)
def test_native_sources_required_in_sdist(
    release: tuple[Path, dict[str, str], dict[str, str]], tmp_path: Path, name: str
) -> None:
    del release[2][f"infinite_intelligence_token_engine-1.2.3/{name}"]
    result = validate(release, tmp_path)
    assert result.returncode != 0
    assert "missing" in result.stdout.lower()
