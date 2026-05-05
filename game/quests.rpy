default active_quests = []
default completed_quests = []
default quest_notes = {}

init python:
    QUEST_DEFINITIONS = {
        "find_dispatcher": {
            "id": "find_dispatcher",
            "title": "Найти диспетчера",
            "description": "Диспетчер не отвечает по связи. Нужно выяснить, где он.",
        },
    }

    def start_quest(quest_id):
        if quest_id not in active_quests and quest_id not in completed_quests:
            active_quests.append(quest_id)
            renpy.notify("Задание: " + get_quest_title(quest_id))

    def complete_quest(quest_id):
        if quest_id in active_quests:
            active_quests.remove(quest_id)
        if quest_id not in completed_quests:
            completed_quests.append(quest_id)
            renpy.notify("Задание завершено: " + get_quest_title(quest_id))

    def is_quest_active(quest_id):
        return quest_id in active_quests

    def is_quest_completed(quest_id):
        return quest_id in completed_quests

    def add_quest_note(quest_id, note_text):
        quest_notes.setdefault(quest_id, [])
        if note_text not in quest_notes[quest_id]:
            quest_notes[quest_id].append(note_text)

    def get_quest_title(quest_id):
        return QUEST_DEFINITIONS.get(quest_id, {}).get("title", quest_id)

    def get_quest_description(quest_id):
        return QUEST_DEFINITIONS.get(quest_id, {}).get("description", "Описание отсутствует.")
