screen quick_access_screen():
    zorder 50

    frame:
        align (0.98, 0.02)
        has hbox
        spacing 8

        textbutton "Инвентарь" action Show("inventory_screen")
        textbutton "Журнал" action Show("quest_journal_screen")
        textbutton "Карта" action Show("location_map_screen")


screen inventory_screen():
    modal True
    zorder 100
    default selected_item = None

    frame:
        align (0.5, 0.5)
        xsize 760
        ysize 520
        has vbox
        spacing 14

        text "Инвентарь" size 34

        if inventory_items:
            hbox:
                spacing 24

                vbox:
                    spacing 6
                    for item_id in inventory_items:
                        textbutton get_item_name(item_id) action SetScreenVariable("selected_item", item_id)

                frame:
                    xfill True
                    yfill True
                    if selected_item:
                        text get_item_description(selected_item)
                    else:
                        text "Выберите предмет."
        else:
            text "Инвентарь пуст."

        textbutton "Вернуться" action Hide("inventory_screen")


screen quest_journal_screen():
    modal True
    zorder 100

    frame:
        align (0.5, 0.5)
        xsize 820
        ysize 560
        has vbox
        spacing 14

        text "Журнал" size 34

        text "Активные задания" size 24
        if active_quests:
            for quest_id in active_quests:
                frame:
                    xfill True
                    has vbox
                    spacing 4
                    text get_quest_title(quest_id) bold True
                    text get_quest_description(quest_id)
                    if quest_notes.get(quest_id):
                        for note in quest_notes.get(quest_id, []):
                            text "• [note]"
        else:
            text "Активных заданий нет."

        text "Завершенные задания" size 24
        if completed_quests:
            for quest_id in completed_quests:
                text get_quest_title(quest_id)
        else:
            text "Завершенных заданий нет."

        textbutton "Вернуться" action Hide("quest_journal_screen")


screen location_map_screen():
    modal True
    zorder 100

    frame:
        align (0.5, 0.5)
        xsize 620
        ysize 420
        has vbox
        spacing 12

        text "Карта" size 34
        text "Текущая локация: [LOCATION_DEFINITIONS[current_location]['name']]"

        textbutton "Общежитие" action [Hide("location_map_screen"), Jump("loc_dormitory")]
        textbutton "Диспетчерская" action [Hide("location_map_screen"), Jump("loc_dispatch_room")]
        textbutton "Двор" action [Hide("location_map_screen"), Jump("loc_yard")]

        textbutton "Вернуться" action Hide("location_map_screen")
