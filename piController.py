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
        data = next((x for x in data if x.get("alarmActive", x.get("AlarmActive")) is True), None)

    if not isinstance(data, dict):
        return None
    print(f"Data received: {data}")
    
    arrival_time = data.get("arrivalTime") or data.get("ArrivalTime")
    journey_minutes = data.get("journeyMinutes", data.get("JourneyMinutes"))
    prep_minutes = data.get("prepMinutes", data.get("PrepMinutes"))
    alarm_active = data.get("alarmActive", data.get("AlarmActive"))
    if arrival_time is None or journey_minutes is None or prep_minutes is None:
        return None
    
    arrival_time = datetime.fromisoformat(arrival_time)
    
    print(f"Arrival time: {arrival_time.isoformat()}")

    utc_time = (
        arrival_time.astimezone(timezone.utc)
        - timedelta(minutes=int(journey_minutes) + int(prep_minutes))
    )

    print(f"Alarm time (UTC): {utc_time.isoformat()}")

    return {
        "alarmTime": utc_time,
        "active": alarm_active,
    }

