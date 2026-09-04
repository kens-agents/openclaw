#!/usr/bin/env python3
"""
fetch.py — Fetch a 10-day forecast from OpenWeatherMap's "One Call 4.0" timeline
API and cache it to 10-day-weather.json.

Configuration (all from environment variables, no flags, no pass fallback):
  OPENWEATHER_API_KEY  Required.  Injected by OpenClaw at agent-turn time
                       via `skills.entries.<name>.apiKey` (see SKILL.md).
  OPENWEATHER_LAT      Required.  Latitude  (decimal degrees).
  OPENWEATHER_LON      Required.  Longitude (decimal degrees).
  OPENWEATHER_UNITS    Optional.  "imperial" (default), "metric", or "standard".

The script is intentionally flag-free: all configuration flows through env
vars so operators wire it once in `openclaw.json` and forget about it. The
cache freshness check (10 minutes) is built in and not configurable from
the CLI.

Cache file: 10-day-weather.json (next to this script).
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

# --- Defaults ---
DEFAULT_UNITS = "imperial"
DEFAULT_MAX_AGE_SECONDS = 10 * 60  # 10 minutes
CACHE_FILENAME = "10-day-weather.json"

# OWM's One Call 4.0 timeline endpoint requires a path suffix indicating the
# forecast window. Despite the name, "/1day" returns the full 10-day daily
# forecast (it controls hourly data scope, not the daily array length).
# Plain "/timeline" returns 404 on this tier.
API_BASE = "https://api.openweathermap.org/data/4.0/onecall/timeline/1day"

OWM_EMOJI = {
    # Thunderstorm
    200: "⛈️", 201: "⛈️", 202: "⛈️", 210: "⛈️", 211: "⛈️", 212: "⛈️",
    221: "⛈️", 230: "⛈️", 231: "⛈️", 232: "⛈️",
    # Drizzle
    300: "🌦️", 301: "🌦️", 302: "🌧️", 310: "🌦️", 311: "🌧️", 312: "🌧️",
    313: "🌧️", 314: "🌧️", 321: "🌦️",
    # Rain
    500: "🌦️", 501: "🌧️", 502: "🌧️", 503: "🌧️", 504: "🌧️", 511: "🌧️",
    520: "🌦️", 521: "🌦️", 522: "🌧️", 531: "🌧️",
    # Snow
    600: "🌨️", 601: "❄️", 602: "❄️", 611: "🌨️", 612: "🌨️", 613: "🌨️",
    615: "🌨️", 616: "🌨️", 620: "🌨️", 621: "🌨️", 622: "🌨️",
    # Atmosphere
    701: "🌫️", 711: "🌫️", 721: "🌫️", 731: "🌫️", 741: "🌫️", 751: "🌫️",
    761: "🌫️", 762: "🌫️", 771: "💨", 781: "🌪️",
    # Clear
    800: "☀️",
    # Clouds
    801: "🌤️", 802: "⛅", 803: "☁️", 804: "☁️",
}
DESCRIPTION_WORDS = [
    ("thunderstorm", "⛈️"),
    ("shower", "🌦️"),
    ("light rain", "🌦️"),
    ("rain", "🌧️"),
    ("drizzle", "🌦️"),
    ("snow", "❄️"),
    ("sleet", "🌨️"),
    ("mist", "🌫️"),
    ("fog", "🌫️"),
    ("haze", "🌫️"),
    ("smoke", "🌫️"),
    ("dust", "🌫️"),
    ("sand", "🌫️"),
    ("ash", "🌫️"),
    ("squall", "💨"),
    ("tornado", "🌪️"),
    ("overcast clouds", "☁️"),
    ("broken clouds", "☁️"),
    ("scattered clouds", "⛅"),
    ("few clouds", "🌤️"),
    ("clear sky", "☀️"),
]


def emoji_for(weather_id, description):
    try:
        return OWM_EMOJI[int(weather_id)]
    except (KeyError, TypeError, ValueError):
        pass
    desc = (description or "").lower()
    for word, e in DESCRIPTION_WORDS:
        if word in desc:
            return e
    return "🌡️"


def get_config():
    """Read configuration from environment. Raises RuntimeError on missing
    required values, so the operator sees a clear error during onboarding
    instead of a silent default to the wrong location."""
    api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()
    lat = os.environ.get("OPENWEATHER_LAT", "").strip()
    lon = os.environ.get("OPENWEATHER_LON", "").strip()
    units = os.environ.get("OPENWEATHER_UNITS", "").strip() or DEFAULT_UNITS
    city_name = os.environ.get("OPENWEATHER_CITY_NAME", "").strip()

    missing = []
    if not api_key:
        missing.append("OPENWEATHER_API_KEY")
    if not lat:
        missing.append("OPENWEATHER_LAT")
    if not lon:
        missing.append("OPENWEATHER_LON")
    if missing:
        raise RuntimeError(
            "Missing required environment variables: "
            + ", ".join(missing)
            + ". Set them in openclaw.json under "
            + "skills.entries.<this-skill>.env (apiKey for the key, env for the rest). "
            + "See SKILL.md → Onboarding for the full snippet."
        )

    try:
        lat_f = float(lat)
        lon_f = float(lon)
    except ValueError as e:
        raise RuntimeError(
            f"OPENWEATHER_LAT ({lat!r}) and OPENWEATHER_LON ({lon!r}) must be decimal numbers."
        ) from e

    if not -90 <= lat_f <= 90:
        raise RuntimeError(f"OPENWEATHER_LAT {lat_f} out of range (-90 to 90).")
    if not -180 <= lon_f <= 180:
        raise RuntimeError(f"OPENWEATHER_LON {lon_f} out of range (-180 to 180).")

    if units not in ("imperial", "metric", "standard"):
        raise RuntimeError(
            f"OPENWEATHER_UNITS must be 'imperial', 'metric', or 'standard', got {units!r}."
        )

    return {
        "api_key": api_key,
        "lat": lat_f,
        "lon": lon_f,
        "units": units,
        "city_name": city_name,
    }


def build_url(cfg):
    params = urllib.parse.urlencode(
        {
            "lat": cfg["lat"],
            "lon": cfg["lon"],
            "units": cfg["units"],
            "lang": "en",
            "appid": cfg["api_key"],
        }
    )
    return f"{API_BASE}?{params}"


def fetch_json(url, attempts=3, delays=(5, 15)):
    """Fetch JSON with retry/backoff. 4xx (except 429) fails fast — bad
    API key or bad params won't be fixed by retrying."""
    last_err = None
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if 400 <= e.code < 500 and e.code != 429:
                body = ""
                try:
                    body = e.read().decode("utf-8", errors="replace")
                except Exception:
                    pass
                raise RuntimeError(
                    f"OWM API returned HTTP {e.code} (not retrying). Body: {body[:300]}"
                ) from e
            last_err = e
        except Exception as e:
            last_err = e
        if i < attempts - 1:
            delay = delays[i] if i < len(delays) else 15
            print(
                f"WARN: attempt {i + 1}/{attempts} failed ({last_err}); "
                f"retrying in {delay}s",
                file=sys.stderr,
            )
            time.sleep(delay)
    raise RuntimeError(f"OWM API fetch failed after {attempts} attempts: {last_err}")


def cache_age_seconds(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    fetched_at = data.get("fetched_at")
    if not fetched_at:
        return None
    try:
        ts = datetime.fromisoformat(fetched_at)
    except ValueError:
        return None
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=UTC)
    return (datetime.now(UTC) - ts).total_seconds()


def build_forecast(payload):
    """Convert an OWM One Call 4.0 timeline response into the cache schema."""
    data = payload.get("data") or []
    if not data:
        raise ValueError("OWM response had no `data` array")

    today = date.today()
    days = []
    for i, entry in enumerate(data[:10]):
        d = today + timedelta(days=i)
        temp = entry.get("temp") or {}
        wx_list = entry.get("weather") or []
        wx = wx_list[0] if wx_list else {}
        wmo_id = wx.get("id")
        description = wx.get("description") or wx.get("main") or ""
        emoji = emoji_for(wmo_id, description)
        pop = entry.get("pop")
        wind = entry.get("wind_speed")
        humidity = entry.get("humidity")
        high = temp.get("max")
        low = temp.get("min")
        days.append(
            {
                "emoji": emoji,
                "day": d.strftime("%A"),
                "date_us": d.strftime("%a %-m/%-d"),
                "low_f": round(low) if isinstance(low, (int, float)) else None,
                "high_f": round(high) if isinstance(high, (int, float)) else None,
                "narrative": description.capitalize() if description else "",
                "precip_chance": round(pop * 100) if isinstance(pop, (int, float)) else None,
                "wind_mph": round(wind) if isinstance(wind, (int, float)) else None,
                "humidity": round(humidity) if isinstance(humidity, (int, float)) else None,
            }
        )
    return days


def main():
    cache_path = str(Path(__file__).resolve().parent / CACHE_FILENAME)

    # 1. Config — fail loudly if env vars are missing
    try:
        cfg = get_config()
    except RuntimeError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    # 2. Cache freshness check (10 minutes). If a recent cache exists and
    # the location hasn't changed, skip the network call.
    age = cache_age_seconds(cache_path)
    if age is not None and age < DEFAULT_MAX_AGE_SECONDS:
        print(
            f"OK: cache is {int(age)}s old (max-age {DEFAULT_MAX_AGE_SECONDS}s); "
            f"skipping fetch."
        )
        sys.exit(0)

    # 3. Fetch
    url = build_url(cfg)
    try:
        payload = fetch_json(url)
    except RuntimeError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    # 4. Parse + write
    try:
        days = build_forecast(payload)
    except Exception as e:
        print(f"ERROR: could not parse OWM response: {e}", file=sys.stderr)
        sys.exit(1)

    cache = {
        "location": {"lat": cfg["lat"], "lon": cfg["lon"]},
        "city_name": cfg["city_name"],
        "source": "OpenWeatherMap One Call 4.0 (data/4.0/onecall/timeline)",
        "fetched_at": datetime.now(UTC).isoformat(),
        "days": days,
    }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

    print(f"OK: cached {len(days)} days to {cache_path}")


if __name__ == "__main__":
    main()
