default marker_position = 0.0
default marker_direction = 1
default fight_running = False
default fight_damage = 0
default ellie_name = "Ellie"
default ellie_hp = 100
default ellie_max = 100
default player_hp = 50
default player_max_hp = 50

init python:
    def move_marker():

        store.marker_position += store.marker_direction * 0.015

        if store.marker_position >= 1.0:
            store.marker_position = 1.0
            store.marker_direction = -1

        elif store.marker_position <= 0.0:
            store.marker_position = 0.0
            store.marker_direction = 1

screen fight_minigame():

    modal True

    add "images/ellie.png":
        zoom 0.75
        xalign 0.5
        yalign 0.93

    text "[ellie_name]":
        xalign 0.5
        yalign 0.8
        size 35
        color "#ffffff"

    text "HP: [ellie_hp]/[ellie_max]":
        xalign 0.5
        yalign 0.82
        size 25
        color "#ffffff"

    fixed:
        xalign 0.5
        yalign 0.9
        xsize 600
        ysize 70

        add Solid("#ffffff"):
            xsize 600
            ysize 70

        add Solid("#242424"):
            xpos 5
            ypos 5
            xsize 590
            ysize 60

        add Solid("#d1d1d1"):
            xpos 275
            ypos 5
            xsize 50
            ysize 60

        add Solid("#ffffff"):
            xpos 5 + int(marker_position * 578)
            ypos 5
            xsize 12
            ysize 60
        
        timer 0.02 repeat True action Function(move_marker)

        textbutton "ATTACK":
            xalign 0.5
            yalign 0.88
            action Return(marker_position)

label fight_minigame:

    $ ellie_hp = ellie_max

    while ellie_hp > 0:

        $ marker_position = 0.0
        $ marker_direction = 1

        call screen fight_minigame

        $ accuracy = abs(_return - 0.5)

        $ fight_damage = max(1, int(30 * (1 - accuracy * 2)))

        $ ellie_hp = max(0, ellie_hp - fight_damage)

        if ellie_hp < 0:
            $ ellie_hp = 0
            return

        "You dealt [fight_damage] damage!"

    "You got her!"

    return