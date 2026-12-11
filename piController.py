from datetime import datetime, timedelta, timezone
import requests

POLL_SECONDS = 30

BASE_URL = "https://smart-station-rest-d0db4913-f4c3exh7gxd6fvhh.westeurope-01.azurewebsites.net/api/journeys"


class JourneyApiClient:
    def __init__(self, base_url=BASE_URL, http_session=None, timeout=10):
        self.base_url = base_url
        self.http_session = http_session or requests.Session()
        self.timeout = timeout

    def get_all(self):
        now = datetime.now(timezone.utc)
        response = self.http_session.get(
            self.base_url,
            timeout=self.timeout,
            params={
                "startDate": (now + timedelta(seconds=-POLL_SECONDS)).isoformat(),
                "endDate": (now + timedelta(days=1)).isoformat(),
            },
        )
        print("API response:", response.text)
        response.raise_for_status()
        if response.status_code != 200 and response.status_code != 204:
            raise Exception(f"API request failed with status code {response.status_code}")
        return response.json()


def _to_utc(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def parse_alarm_config(data):
    if isinstance(data, list):
        data = next(
            (
                item
                for item in data
                if item.get("alarmActive", item.get("AlarmActive")) is True
            ),
            None,
        )

    if not isinstance(data, dict):
        return None

    arrival_time = data.get("arrivalTime") or data.get("ArrivalTime")
    journey_minutes = data.get("journeyMinutes") or data.get("JourneyMinutes")
    prep_minutes = data.get("prepMinutes") or data.get("PrepMinutes")
    alarm_active = data.get("alarmActive") or data.get("AlarmActive")
    alarm_time = data.get("alarmTime") or data.get("AlarmTime")

    if arrival_time is None or journey_minutes is None or prep_minutes is None:
        return None

    alarm_time_utc = _to_utc(alarm_time)
    print("Parsed alarm config:", {
        "alarmTime": alarm_time_utc.isoformat(),
        "active": bool(alarm_active)
    })
    return {"alarmTime": alarm_time_utc, "active": bool(alarm_active)}


api_client = JourneyApiClient()


def get_alarm_config():
    try:
        return parse_alarm_config(api_client.get_all())
    except Exception as e:
        print("Error fetching alarm config:", e)
        return None

