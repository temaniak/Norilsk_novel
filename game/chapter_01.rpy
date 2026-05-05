label chapter_01_start:
    $ current_chapter = 1
    show screen quick_access_screen

    narrator "Утро здесь не начинается. Оно просто становится чуть светлее, и серый снег проступает за стеклом."
    narrator "Рация на тумбочке хрипит, но слов не разобрать."

    protagonist "Если диспетчер молчит, значит, что-то случилось."

    $ start_quest("find_dispatcher")
    $ add_quest_note("find_dispatcher", "Рация молчит. Нужно проверить диспетчерскую.")

    jump loc_dormitory
