import time

NOTES = {
    "A5":880,
    "C5": 523,
    "C#5": 554,
    "D5": 587,
    "D#5": 622,
    "E5":659,
    "F#5":739,
    "G5":784,
    "A4": 440,
    "A#4": 466,
    "B4": 494,
    "C4": 262,
    "D4": 294,
    "E4": 330,
    "F4": 349,
    "G4": 392,
    "REST": 0,
}

MELODY = [
    ("F#5", 0.25),
    ("E5", 0.25),
    ("F#5", 0.125),
    ("A5", 0.125),
    ("D5", 0.25),
    ("F#5", 0.25),
    ("E5", 0.25),
    ("F#5", 0.125),
    ("A5", 0.125),
    ("D5", 0.25),
    ("G5", 0.125),
    ("F#5", 0.125),
    ("E5", 0.125),
    ("D5", 0.125),
    ("C#5", 0.125),
    ("D5", 0.125),
    ("E5", 0.125),
    ("C#5", 0.125),
    ("D5", 0.125),
    ("E5", 0.125),
    ("F#5", 0.125),
    ("G5", 0.125),
    ("A5", 0.125),
    ]
Error_BEEP_MELODY = [
    ("D5", 0.125),
    ("D#5", 0.125),
    ("A#4", 0.25),
]


def play_melody(buzzer):
    for note, duration in MELODY:
        freq = NOTES[note]
        if freq == 0:
            buzzer.ChangeDutyCycle(0)
        else:
            buzzer.ChangeFrequency(freq)
            buzzer.ChangeDutyCycle(50)
        time.sleep(duration)
        buzzer.ChangeDutyCycle(0)
        time.sleep(0.03)

def play_error_beep(buzzer):
    for note, duration in Error_BEEP_MELODY:
        freq = NOTES[note]
        if freq == 0:
            buzzer.ChangeDutyCycle(0)
        else:
            buzzer.ChangeFrequency(freq)
            buzzer.ChangeDutyCycle(50)
        time.sleep(duration)
        buzzer.ChangeDutyCycle(0)
        time.sleep(0.03)
