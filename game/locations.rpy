init python:
    LOCATION_DEFINITIONS = {
        "dormitory": {
            "id": "dormitory",
            "name": "Общежитие",
        },
        "dispatch_room": {
            "id": "dispatch_room",
            "name": "Диспетчерская",
        },
        "yard": {
            "id": "yard",
            "name": "Двор",
        },
    }


label loc_dormitory:
    $ current_location = "dormitory"
    $ visit_location("dormitory")
    scene bg dormitory
    show screen quick_access_screen

    narrator "Комната гудит трубами. За окном снег трет стекло, будто кто-то пытается стереть город."

    menu:
        "Осмотреть стол":
            call inspect_dormitory_table
            jump loc_dormitory

        "Пойти в диспетчерскую":
            jump loc_dispatch_room

        "Выйти во двор":
            jump loc_yard

        "Остаться и прислушаться":
            narrator "В стене щелкает реле. Потом снова становится тихо."
            jump loc_dormitory


label loc_dispatch_room:
    $ current_location = "dispatch_room"
    $ visit_location("dispatch_room")
    scene bg dispatch_room
    show screen quick_access_screen

    narrator "Диспетчерская пуста. На пульте дрожит зеленая лампа, но трубка молчит."

    menu:
        "Проверить пульт":
            call check_dispatch_room
            jump loc_dispatch_room

        "Позвать диспетчера":
            call talk_dispatcher_absence
            jump loc_dispatch_room

        "Вернуться в общежитие":
            jump loc_dormitory

        "Выйти во двор":
            jump loc_yard


label loc_yard:
    $ current_location = "yard"
    $ visit_location("yard")
    scene bg yard
    show screen quick_access_screen

    narrator "Во дворе ветер режет дыхание на короткие куски. Между корпусами тянется желтый свет."

    menu:
        "Осмотреть двор":
            narrator "Следы быстро засыпает снегом. Один ряд ведет к диспетчерской."
            $ set_flag("saw_yard_tracks")
            $ add_quest_note("find_dispatcher", "Во дворе были свежие следы к диспетчерской.")
            jump loc_yard

        "Пойти в диспетчерскую":
            jump loc_dispatch_room

        "Вернуться в общежитие":
            jump loc_dormitory
