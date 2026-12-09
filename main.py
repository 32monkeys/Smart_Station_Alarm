from datetime import datetime, timezone
from time import sleep

import alarm
import piController


POLL_SECONDS = 30


def main():
    alarm.setup()
    last_alarm_date = None

    try:
        while True:
            try:
                config = piController.get_alarm_config()
            except Exception as error:
                print("Could not get alarm settings:", error)
                sleep(POLL_SECONDS)
                continue

            if config:
                now_utc = datetime.now(timezone.utc)
                alarm_due = (
                    config["active"]
                    and now_utc >= config["alarmTime"]
                )

                if alarm_due:
                    print("Alarm ringing at", config["alarmTime"].isoformat())
                    config["active"] = alarm.ring()
            sleep(POLL_SECONDS)
    except KeyboardInterrupt:
        print("Stopping alarm app")
    finally:
        alarm.cleanup()


if __name__ == "__main__":
    main()
