default marker_position = 0.0
default marker_direction = 1
default fight_running = False
default fight_damage = 0

screen fight_minigame():

    modal True

    # Meter background
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 70
        background "#333333"

        # Center target
        add Solid("#e5c34b"):
            xpos 275
            ypos 0
            xsize 50
            ysize 70

        # Moving marker
        add Solid("#ffffff"):
            xpos int(marker_position * 550)
            ypos 5
            xsize 12
            ysize 60

    textbutton "CLICK!":
        xalign 0.5
        yalign 0.7
        action Return(int(abs(marker_position - 0.5) * 100))


label fight_test:

    $ marker_position = 0.0

    "Prepare to attack!"

    $ fight_damage = 0

    call screen fight_minigame

    $ fight_damage = max(1, 20 - _return)

    "You dealt [fight_damage] damage!"

    return