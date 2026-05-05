default inventory_items = []

init python:
    ITEM_DEFINITIONS = {
        "old_key": {
            "id": "old_key",
            "name": "Старый ключ",
            "description": "Тяжелый ключ с облезшей биркой. На металле выступила темная ржавчина.",
        },
        "folded_note": {
            "id": "folded_note",
            "name": "Сложенная записка",
            "description": "Листок сложен вчетверо. Внутри короткая фраза: «Не жди диспетчера у пульта».",
        },
    }

    def add_item(item_id):
        if item_id not in inventory_items:
            inventory_items.append(item_id)
            renpy.notify("Получено: " + get_item_name(item_id))

    def remove_item(item_id):
        if item_id in inventory_items:
            inventory_items.remove(item_id)

    def has_item(item_id):
        return item_id in inventory_items

    def get_item_name(item_id):
        return ITEM_DEFINITIONS.get(item_id, {}).get("name", item_id)

    def get_item_description(item_id):
        return ITEM_DEFINITIONS.get(item_id, {}).get("description", "Описание отсутствует.")
