default persistent.reduce_menu_motion = False

transform background_breathe:
    subpixel True
    zoom 1.035
    xalign 0.5
    yalign 0.5
    linear 12.0 zoom 1.055
    linear 12.0 zoom 1.035
    repeat

transform hanging_card_sway(base_angle=-1.0, delay=0.0):
    subpixel True
    anchor (0.5, 0.0)
    rotate base_angle
    pause delay
    block:
        ease 3.2 rotate (base_angle * -0.72)
        ease 3.2 rotate base_angle
        repeat

transform overlay_appear:
    alpha 0.0
    yoffset 18
    easeout 0.22 alpha 1.0 yoffset 0

init:
    style hanging_menu_button:
        xsize 300
        ysize 200
        background Transform("gui/card-idle.webp", xsize=300, ysize=200)
        hover_background Transform("gui/card-hover.webp", xsize=300, ysize=200)
        insensitive_background Transform("gui/card-idle.webp", xsize=300, ysize=200, matrixcolor=SaturationMatrix(0.0))
        focus_mask True
        padding (18, 18)

    style hanging_menu_label:
        font "gui/fonts/Gloock-Regular.ttf"
        size 31
        color "#F4F1E9"
        hover_color "#FFFFFF"
        outlines [(2, "#0C0E12CC", 0, 1)]
        textalign 0.5

    style overlay_heading:
        font "gui/fonts/Gloock-Regular.ttf"
        size 54
        color "#F2EFE7"
        textalign 0.5

    style overlay_body:
        font "gui/fonts/InstrumentSans-Regular.ttf"
        size 28
        color "#D1D3D2"
        line_spacing 8
        textalign 0.5

    style overlay_button:
        background Solid("#D8D7D0")
        hover_background Solid("#9B3C49")
        selected_background Solid("#9B3C49")
        xminimum 250
        yminimum 72
        padding (24, 16)

    style overlay_button_text:
        font "gui/fonts/InstrumentSans-Regular.ttf"
        size 25
        color "#171A1E"
        hover_color "#FFFFFF"
        selected_color "#FFFFFF"
        textalign 0.5

screen main_menu():
    tag menu

    if persistent.reduce_menu_motion:
        add "gui/menu-background.webp"
    else:
        add "gui/menu-background.webp" at background_breathe
    add Solid("#1114193D")

    fixed:
        add Solid("#D8DAD53D"):
            xpos 329
            ypos 0
            xsize 2
            ysize 228

        add Solid("#D8DAD53D"):
            xpos 687
            ypos 0
            xsize 2
            ysize 490

        add Solid("#D8DAD53D"):
            xpos 1044
            ypos 0
            xsize 2
            ysize 190

        add Solid("#D8DAD53D"):
            xpos 1398
            ypos 0
            xsize 2
            ysize 438

        add Solid("#D8DAD53D"):
            xpos 1704
            ypos 0
            xsize 2
            ysize 250

        use hanging_card(
            _("Новая игра"),
            Start(),
            180,
            210,
            -1.8,
            0.0
        )

        use hanging_card(
            _("Продолжить"),
            Show("message_overlay", message=_("Сохранений пока нет. Они появятся после добавления первой главы.")),
            538,
            470,
            1.35,
            0.65
        )

        use hanging_card(
            _("Настройки"),
            Show("settings_overlay"),
            895,
            172,
            -1.1,
            0.25
        )

        use hanging_card(
            _("Авторы"),
            Show("credits_overlay"),
            1248,
            420,
            1.65,
            0.85
        )

        use hanging_card(
            _("Выход"),
            Show("exit_overlay"),
            1554,
            232,
            -1.4,
            0.4
        )

    text _("КОСНИТЕСЬ ФОТОГРАФИИ"):
        font "gui/fonts/InstrumentSans-Regular.ttf"
        size 18
        color "#E5E4DEAA"
        kerning 4
        xalign 0.5
        yalign 0.955


screen hanging_card(label, action, xpos, ypos, angle, delay):
    if persistent.reduce_menu_motion:
        button:
            style "hanging_menu_button"
            action action
            xpos xpos
            ypos ypos
            at Transform(rotate=angle, anchor=(0.5, 0.0))

            text label:
                style "hanging_menu_label"
                xalign 0.5
                ypos 45
                xmaximum 252
    else:
        button:
            style "hanging_menu_button"
            action action
            xpos xpos
            ypos ypos
            at hanging_card_sway(angle, delay)

            text label:
                style "hanging_menu_label"
                xalign 0.5
                ypos 45
                xmaximum 252


screen overlay_shell():
    modal True
    zorder 200

    add Solid("#080A0DD9")

    frame:
        at overlay_appear
        xalign 0.5
        yalign 0.5
        xsize 760
        yminimum 470
        background Solid("#1A1E23F7")
        padding (64, 54)

        transclude


screen message_overlay(message):
    use overlay_shell:
        vbox:
            xfill True
            spacing 34

            text _("Пока тихо"):
                style "overlay_heading"
                xalign 0.5

            text message:
                style "overlay_body"
                xalign 0.5

            textbutton _("Вернуться"):
                style_prefix "overlay"
                xalign 0.5
                action Hide("message_overlay")


screen settings_overlay():
    use overlay_shell:
        vbox:
            xfill True
            spacing 28

            text _("Настройки"):
                style "overlay_heading"
                xalign 0.5

            text _("Громкость музыки"):
                style "overlay_body"
                xalign 0.5

            bar:
                value Preference("music volume")
                xmaximum 560
                xalign 0.5

            textbutton _("Уменьшить движение"):
                style_prefix "overlay"
                xalign 0.5
                action ToggleField(persistent, "reduce_menu_motion")
                selected persistent.reduce_menu_motion

            textbutton _("Готово"):
                style_prefix "overlay"
                xalign 0.5
                action Hide("settings_overlay")


screen credits_overlay():
    use overlay_shell:
        vbox:
            xfill True
            spacing 32

            text _("Авторы"):
                style "overlay_heading"
                xalign 0.5

            text _("Идея и будущая история — автор проекта.\nДизайн-система и интерактивный прототип — первый этап разработки."):
                style "overlay_body"
                xalign 0.5

            textbutton _("Вернуться"):
                style_prefix "overlay"
                xalign 0.5
                action Hide("credits_overlay")


screen exit_overlay():
    use overlay_shell:
        vbox:
            xfill True
            spacing 36

            text _("Покинуть историю?"):
                style "overlay_heading"
                xalign 0.5

            text _("Несохранённый прогресс может быть потерян."):
                style "overlay_body"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 24

                textbutton _("Остаться"):
                    style_prefix "overlay"
                    action Hide("exit_overlay")

                textbutton _("Выйти"):
                    style_prefix "overlay"
                    action Quit(confirm=False)


screen story_placeholder():
    modal True

    add "gui/menu-background.webp"
    add Solid("#090B0ECC")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 34

        text _("История ещё не написана"):
            style "overlay_heading"
            xalign 0.5

        text _("Главное меню готово. Следующий этап — сценарий и первая глава."):
            style "overlay_body"
            xalign 0.5

        textbutton _("Вернуться в меню"):
            style_prefix "overlay"
            xalign 0.5
            action Return()
