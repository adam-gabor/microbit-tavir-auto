radio.onReceivedValue(function on_received_value(name: string, value: number) {
    
    if (name == "x") {
        Xertek = value
    }
    
    if (name == "y") {
        Yertek = value
    }
    
    if (name == "d" && value == 1) {
        music.play(music.builtinPlayableSoundEffect(soundExpression.hello), music.PlaybackMode.InBackground)
    }
    
})
let Yertek = 0
let Xertek = 0
radio.setGroup(1)
music._playDefaultBackground(music.builtInPlayableMelody(Melodies.PowerUp), music.PlaybackMode.InBackground)
basic.showIcon(IconNames.Triangle)
basic.forever(function on_forever() {
    CutebotPro.pwmCruiseControl(Yertek - Xertek, Yertek + Xertek)
})
