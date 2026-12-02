from datetime import datetime, timedelta, timezone

import requests


BASE_URL = "https://smart-station-rest-d0db4913-f4c3exh7gxd6fvhh.westeurope-01.azurewebsites.net/api/journeys"

def get_all():
    response = requests.get(BASE_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def get_alarm_config():
    data = get_all()
    if isinstance(data, list):
        if not data:
            return None
        data = data[0]

    if not isinstance(data, dict):
        return None

    utc_text = data.get("alarmTimeUtc") or data.get("AlarmTimeUtc")
    offset_minutes = data.get("timezoneOffsetMinutes")
    if offset_minutes is None:
        offset_minutes = data.get("TimezoneOffsetMinutes")
    active = data.get("active", data.get("Active", False))

    if utc_text is None or offset_minutes is None:
        return None

    if utc_text.endswith("Z"):
        utc_text = utc_text[:-1] + "+00:00"
    utc_time = datetime.fromisoformat(utc_text)
    if utc_time.tzinfo is None:
        utc_time = utc_time.replace(tzinfo=timezone.utc)
    utc_time = utc_time.astimezone(timezone.utc)

    local_timezone = timezone(timedelta(minutes=int(offset_minutes)))
    local_time = utc_time.astimezone(local_timezone)

    return {
        "utcTime": utc_time,
        "localTime": local_time,
        "timezoneOffsetMinutes": int(offset_minutes),
        "active": bool(active),
    }

