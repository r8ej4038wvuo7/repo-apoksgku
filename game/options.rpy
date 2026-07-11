define config.name = _("Visual Novel")
define config.version = "0.1.0"
define build.name = "horror_novel_menu"

define config.screen_width = 1920
define config.screen_height = 1080
define config.check_conflicting_properties = True

define config.window = "auto"
define config.window_show_transition = Dissolve(0.2)
define config.window_hide_transition = Dissolve(0.2)

define config.has_sound = True
define config.has_music = True
define config.has_voice = True

default preferences.text_cps = 35
default preferences.afm_time = 15

define config.save_directory = "horror-novel-menu-1783770671"

init python:
    build.classify("**~", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("game/**.rpy", "archive")
    build.classify("game/**.webp", "archive")
    build.classify("game/**.ttf", "archive")
