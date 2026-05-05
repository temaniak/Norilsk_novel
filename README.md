# Norilsk Novel

Norilsk Novel is a Ren'Py 8.x Russian-language visual novel prototype with light quest and adventure elements. The current foundation supports narrative scenes, player choices, quest flags, inventory items, a simple quest journal, a simple location map, and a first test investigation loop.

## Target Version

- Ren'Py 8.x
- Python 3 through Ren'Py where helper functions are useful

## Opening the Project

Open this repository folder in the Ren'Py Launcher as an existing project. The game scripts live in `game/`.

For command-line validation, configure a local Ren'Py SDK path without committing it:

Windows:

```powershell
$env:RENPY_SDK = "C:\Path\To\RenPySDK"
python tools\renpy_cmd.py
python tools\renpy_cmd.py launch
```

macOS:

```bash
export RENPY_SDK="/path/to/RenPySDK"
python tools/renpy_cmd.py
python tools/renpy_cmd.py launch
```

The helper also checks `RENPY_HOME`, then `.codex/renpy-sdk.txt`. Do not commit `.codex/renpy-sdk.txt`.

## Folder Structure

- `game/script.rpy` - small entry point.
- `game/chapter_01.rpy` - first chapter start.
- `game/characters.rpy` - character definitions.
- `game/quest_state.rpy` - save-friendly flags and location state.
- `game/inventory.rpy` - simple inventory data and helpers.
- `game/quests.rpy` - quest definitions and journal helpers.
- `game/screens_quest.rpy` - inventory, journal, map, and quick access screens.
- `game/locations.rpy` - prototype location labels.
- `game/test_content.rpy` - reusable investigation interactions.
- `game/images.rpy` - placeholder image declarations.
- `game/audio.rpy` - placeholder audio declarations.

## Current Prototype Features

- Chapter 1 opening in a bleak Norilsk-inspired setting.
- First quest: "Найти диспетчера".
- Quick access buttons for inventory, journal, and map.
- Dormitory table investigation.
- Test item pickup: "Сложенная записка".
- Conditional dispatch room dialogue based on inventory state.
- Simple map travel between prototype locations.

## Adding Content

Add a quest flag:

```renpy
$ set_flag("saw_warning_light")
if has_flag("saw_warning_light"):
    "Красная лампа все еще мигала в памяти."
```

Add an inventory item:

1. Add the item definition to `ITEM_DEFINITIONS` in `game/inventory.rpy`.
2. Give it to the player with `$ add_item("item_id")`.
3. Check it with `if has_item("item_id"):`.

Add a journal entry:

```renpy
$ add_quest_note("find_dispatcher", "Новая заметка для журнала.")
```

Add a location:

1. Add a new entry to `LOCATION_DEFINITIONS` in `game/locations.rpy`.
2. Add a matching `label loc_new_location`.
3. Add a map button in `location_map_screen`.

Add a narrative scene:

1. Create a small `.rpy` file or use an existing chapter file.
2. Add a readable English label name.
3. Keep player-facing prose and dialogue in Russian.
4. Jump or call the scene from a location or chapter label.

## Known Limitations

- No real art or audio assets are included.
- UI is intentionally simple and text-first.
- Quest and inventory systems are list/dict based prototypes.
- The location map is a prototype navigation screen, not a full point-and-click interface.

## Suggested Next Tasks

1. Add a real Chapter 1 outline with 3-5 short scenes.
2. Replace placeholder backgrounds with temporary concept art or approved assets.
3. Add a persistent objective display to the quick access screen.
4. Expand quest states for investigation progress.
5. Add save/load smoke testing through Ren'Py lint and manual launcher checks.
