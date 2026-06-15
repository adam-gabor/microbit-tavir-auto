def on_received_value(name, value):
    global Xertek, Yertek
    if name == "x":
        Xertek = value
    if name == "y":
        Yertek = value
    if name == "d" and value == 1:
        music.play(music.builtin_playable_sound_effect(soundExpression.hello),
            music.PlaybackMode.IN_BACKGROUND)
radio.on_received_value(on_received_value)

Yertek = 0
Xertek = 0
radio.set_group(1)
music._play_default_background(music.built_in_playable_melody(Melodies.POWER_UP),
    music.PlaybackMode.IN_BACKGROUND)
basic.show_icon(IconNames.TRIANGLE)

def on_forever():
    CutebotPro.pwm_cruise_control(Yertek - Xertek, Yertek + Xertek)
basic.forever(on_forever)
