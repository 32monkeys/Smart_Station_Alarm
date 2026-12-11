from datetime import datetime, timezone
from time import sleep

import alarm
import piController

POLL_SECONDS = 30


class AlarmApplication:
    def __init__(self, alarm_controller=alarm.alarm_controller,
                 config_provider=piController.get_alarm_config,
                 poll_seconds=POLL_SECONDS, sleeper=sleep,
                 clock=lambda: datetime.now(timezone.utc)):
        self.alarm_controller = alarm_controller
        self.config_provider = config_provider
        self.poll_seconds = poll_seconds
        self.sleeper = sleeper
        self.clock = clock
        self.running = False

    def run(self):
        self.alarm_controller.setup()
        self.running = True
        try:
            while self.running:
                self._process_alarm()
                self.sleeper(self.poll_seconds)
        except KeyboardInterrupt:
            print("Stopping alarm app")
        finally:
            self.running = False
            self.alarm_controller.cleanup()

    def _process_alarm(self):
        try:
            config = self.config_provider()
        except Exception as error:
            print("Could not get alarm settings:", error)
            self.alarm_controller.errorBeep()
            return False

        if not config:
            return False

        alarm_due = config["active"] and self.clock() >= config["alarmTime"]
        if alarm_due:
            print("Alarm ringing at", config["alarmTime"].isoformat())
            self.alarm_controller.ring()
        return True


def main():
    AlarmApplication().run()


if __name__ == "__main__":
    main()
