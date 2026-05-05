# AGENTS.md

## Project Rules

Norilsk Novel is a Ren'Py 8.x Russian-language visual novel with light quest and adventure elements.

- Keep the project narrative-first. Use Ren'Py's strengths instead of recreating a general-purpose game engine.
- Use Russian for player-facing dialogue, item names, quest text, location names, and UI labels.
- Use English for file names, labels, Python functions, variable names, and technical comments.
- Store save-relevant mutable game state with Ren'Py `default` statements.
- Avoid initializing save-relevant mutable state only in `init python`.
- Use Python helper functions only where they simplify Ren'Py script.
- Use Ren'Py Screen Language for inventory, quest journal, and map screens.
- Do not add large binary assets unless explicitly requested.
- Do not over-engineer custom frameworks.
- Prefer small, readable `.rpy` files.

## Validation

Try to run Ren'Py lint after changes if Ren'Py is available:

```bash
python tools/renpy_cmd.py
```

This runs `lint --error-code` by default.

If Ren'Py is unavailable, report that validation could not be run and explain how to validate locally.

## Cross-platform SDK Path

Use `tools/renpy_cmd.py` to run Ren'Py checks without committing absolute SDK paths.

SDK path resolution order:
1. `RENPY_SDK` environment variable
2. `RENPY_HOME` environment variable
3. `<project-root>/.codex/renpy-sdk.txt`

Run a custom Ren'Py command:

```bash
python tools/renpy_cmd.py <renpy-command...>
```

Example:

```bash
python tools/renpy_cmd.py launch
```

Notes:
- `tools/renpy_cmd.py` auto-detects project root from its own location.
- On Windows it runs `lib/py3-windows-x86_64/python.exe renpy.py <project_root> <command>`.
- On macOS/Linux it runs `renpy.sh <project_root> <command>`.
- Clear error messages are emitted when SDK files are missing.
