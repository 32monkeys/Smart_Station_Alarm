from gpiozero import TonalBuzzer, Button
from gpiozero.tones import Tone
from time import sleep

def setup():
    global button, buzzer, is_ringing
    button = Button(2)
    buzzer = TonalBuzzer(17)
    is_ringing = False
    button.when_pressed = stop_buzzer
    return button, buzzer


def ring():
    global is_ringing
    is_ringing = True
    try:
        while is_ringing:
            buzzer.play(Tone(440.0))
            sleep(1)
            buzzer.stop()
            sleep(1)
    finally:
        buzzer.stop()


def stop_buzzer():
    global is_ringing
    is_ringing = False
    buzzer.stop()
    print("Button pressed! Buzzer stopped.")


def cleanup():
    buzzer.stop()
    buzzer.close()
    button.close()