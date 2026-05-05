#!/usr/bin/env python3
"""Cross-platform helper for running Ren'Py validation from the repository."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def detect_project_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    if script_dir.name.lower() == "tools":
        return script_dir.parent
    return script_dir


def read_sdk_path_from_file(project_root: Path) -> Path | None:
    sdk_file = project_root / ".codex" / "renpy-sdk.txt"
    if not sdk_file.is_file():
        return None
    raw = sdk_file.read_text(encoding="utf-8").strip()
    if not raw:
        return None
    return Path(os.path.expandvars(raw)).expanduser().resolve()


def resolve_sdk_path(project_root: Path) -> Path:
    env_sdk = os.environ.get("RENPY_SDK", "").strip()
    if env_sdk:
        return Path(os.path.expandvars(env_sdk)).expanduser().resolve()

    env_home = os.environ.get("RENPY_HOME", "").strip()
    if env_home:
        return Path(os.path.expandvars(env_home)).expanduser().resolve()

    file_sdk = read_sdk_path_from_file(project_root)
    if file_sdk is not None:
        return file_sdk

    raise RuntimeError(
        "Ren'Py SDK path not found. Set RENPY_SDK, or fallback to RENPY_HOME, "
        "or create .codex/renpy-sdk.txt containing the SDK root path."
    )


def build_command(project_root: Path, sdk_root: Path, args: list[str]) -> list[str]:
    is_windows = os.name == "nt"
    if is_windows:
        python_bin = sdk_root / "lib" / "py3-windows-x86_64" / "python.exe"
        renpy_entry = sdk_root / "renpy.py"
        if not python_bin.is_file():
            raise FileNotFoundError(
                f"Missing Ren'Py executable: {python_bin}\n"
                "Expected python.exe at lib/py3-windows-x86_64/python.exe in SDK root."
            )
    else:
        python_bin = None
        renpy_entry = sdk_root / "renpy.sh"
        if not renpy_entry.is_file():
            raise FileNotFoundError(
                f"Missing Ren'Py launcher: {renpy_entry}\n"
                "Expected renpy.sh in the SDK root."
            )

    if not renpy_entry.is_file():
        raise FileNotFoundError(f"Missing Ren'Py launcher file: {renpy_entry}")

    command = [str(renpy_entry)]
    if is_windows:
        command.insert(0, str(python_bin))

    return command + [str(project_root), *args]


def main() -> int:
    project_root = detect_project_root()
    args = sys.argv[1:]
    if not args:
        args = ["lint", "--error-code"]

    try:
        sdk_root = resolve_sdk_path(project_root)
        command = build_command(project_root, sdk_root, args)
    except (RuntimeError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    try:
        result = subprocess.run(command, check=False)
    except FileNotFoundError as exc:
        print(
            f"error: failed to start Ren'Py command '{command[0]}': {exc}",
            file=sys.stderr,
        )
        return 1

    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
