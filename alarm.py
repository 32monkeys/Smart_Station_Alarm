from time import sleep
from melody import play_melody, play_error_beep

BUTTON_PIN = 2
BUZZER_PIN = 17


class AlarmController:
    def __init__(self, gpio=None, button_pin=BUTTON_PIN, buzzer_pin=BUZZER_PIN,
                 melody_player=play_melody, sleeper=sleep, error_beep=play_error_beep):
        self.gpio = gpio
        self.button_pin = button_pin
        self.buzzer_pin = buzzer_pin
        self.melody_player = melody_player
        self.sleeper = sleeper
        self.error_beep = error_beep
        self.buzzer = None
        self.is_ringing = False

    def setup(self):
        if self.gpio is None:
            import RPi.GPIO as GPIO
            self.gpio = GPIO

        self.gpio.setmode(self.gpio.BCM)
        self.gpio.setup(
            self.button_pin,
            self.gpio.IN,
            pull_up_down=self.gpio.PUD_UP,
        )
        self.gpio.setup(self.buzzer_pin, self.gpio.OUT)
        self.buzzer = self.gpio.PWM(self.buzzer_pin, 440)
        self.buzzer.start(0)
        self.gpio.add_event_detect(
            self.button_pin,
            self.gpio.FALLING,
            callback=self.stop_buzzer,
            bouncetime=200,
        )
        return self.button_pin, self.buzzer

    def ring(self):
        self.is_ringing = True
        try:
            while self.is_ringing:
                self.melody_player(self.buzzer)
                self.sleeper(1)
        finally:
            self.buzzer.ChangeDutyCycle(0)
        return self.is_ringing
    def errorBeep(self):
        try:
            self.error_beep(self.buzzer)
        finally:
            self.buzzer.ChangeDutyCycle(0)

    def stop_buzzer(self, channel=None):
        self.is_ringing = False
        if self.buzzer is not None:
            self.buzzer.ChangeDutyCycle(0)
        print("Button pressed! Buzzer stopped.")

    def cleanup(self):
        if self.buzzer is not None:
            self.buzzer.stop()
        self.gpio.cleanup([self.button_pin, self.buzzer_pin])


alarm_controller = AlarmController()


def setup():
    return alarm_controller.setup()


def ring():
    return alarm_controller.ring()


def stop_buzzer(channel=None):
    return alarm_controller.stop_buzzer(channel)


def cleanup():
    return alarm_controller.cleanup()
    