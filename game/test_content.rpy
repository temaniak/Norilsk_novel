label inspect_dormitory_table:
    narrator "На столе кружка с застывшим чаем, потрескавшийся блокнот и темная полоса пыли."

    if has_item("folded_note"):
        narrator "Место, где лежала записка, осталось чистым прямоугольником на серой поверхности."
    else:
        narrator "Под блокнотом шуршит сложенный листок."

        menu:
            "Взять записку":
                $ add_item("folded_note")
                $ set_flag("found_folded_note")
                $ add_quest_note("find_dispatcher", "В записке сказано не ждать диспетчера у пульта.")
                narrator "Бумага холодная, будто ее только что принесли с улицы."

            "Оставить на месте":
                narrator "Записка остается под блокнотом. Ее уголок дрожит от сквозняка."

    return


label check_dispatch_room:
    narrator "На панели горит линия внутренней связи. Остальные индикаторы погашены."

    if has_item("folded_note"):
        protagonist "«Не жди диспетчера у пульта»... Значит, пустая комната не случайность."
        $ set_flag("understood_dispatcher_missing")
        $ add_quest_note("find_dispatcher", "Диспетчерская пуста. Записка предупреждала об этом.")
    else:
        protagonist "Пульт работает, но диспетчера нет. Может, он оставил подсказку где-то рядом."
        $ add_quest_note("find_dispatcher", "Диспетчерская пуста, но причина пока не ясна.")

    return


label talk_dispatcher_absence:
    protagonist "Диспетчер?"

    narrator "Ответа нет. Только провод на столе слегка стучит о край панели."

    if has_flag("understood_dispatcher_missing"):
        protagonist "Ладно. Тогда искать нужно не здесь."
        $ complete_quest("find_dispatcher")
    else:
        narrator "Тишина кажется слишком аккуратной."

    return
