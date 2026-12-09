import RPi.GPIO as GPIO
from time import sleep
from melody import play_melody

BUTTON_PIN = 2
BUZZER_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)


def setup():
    global buzzer, is_ringing
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.setup(BUZZER_PIN, GPIO.OUT)
    buzzer = GPIO.PWM(BUZZER_PIN, 440)
    buzzer.start(0)
    is_ringing = False
    GPIO.add_event_detect(
        BUTTON_PIN,
        GPIO.FALLING,
        callback=stop_buzzer,
        bouncetime=200,
    )
    return BUTTON_PIN, buzzer


def ring():
    global is_ringing
    is_ringing = True
    try:
        while is_ringing:
            play_melody(buzzer)
            sleep(1)
    finally:
        buzzer.ChangeDutyCycle(0)
    return is_ringing


def stop_buzzer(channel):
    global is_ringing
    is_ringing = False
    buzzer.ChangeDutyCycle(0)
    print("Button pressed! Buzzer stopped.")


def cleanup():
    buzzer.stop()
    GPIO.cleanup([BUTTON_PIN, BUZZER_PIN])

    