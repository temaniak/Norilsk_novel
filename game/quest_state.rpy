default game_flags = {}
default visited_locations = []
default current_location = "dormitory"
default current_chapter = 1

init python:
    def set_flag(flag_name, value=True):
        game_flags[flag_name] = value

    def has_flag(flag_name):
        return bool(game_flags.get(flag_name, False))

    def visit_location(location_id):
        if location_id not in visited_locations:
            visited_locations.append(location_id)

    def has_visited(location_id):
        return location_id in visited_locations
