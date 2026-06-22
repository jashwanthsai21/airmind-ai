import math
import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional

BASE_AQI_BY_CITY = {
    "delhi": 187, "mumbai": 112, "bangalore": 95, "hyderabad": 121,
    "chennai": 105, "kolkata": 165, "pune": 98, "ahmedabad": 142,
}

DIURNAL_PATTERN = [
    0.85, 0.80, 0.78, 0.76, 0.80, 0.95, 1.15, 1.30,
    1.25, 1.10, 1.00, 0.95, 0.90, 0.88, 0.90, 0.95,
    1.05, 1.20, 1.35, 1.30, 1.15, 1.05, 0.95, 0.90,
]


def get_base_aqi(city: str) -> float:
    return BASE_AQI_BY_CITY.get(city, 150.0)


def _diurnal_factor(hour_of_day: int) -> float:
    return DIURNAL_PATTERN[hour_of_day % 24]


def _seasonal_noise(seed_offset: int = 0) -> float:
    return random.uniform(-12, 12) + seed_offset * 0.01


def forecast_aqi_series(city: str, hours: int = 48, start_hour: int = 0) -> List[Dict]:
    base = get_base_aqi(city)
    series = []
    for i in range(hours):
        hour_of_day = (start_hour + i) % 24
        diurnal = _diurnal_factor(hour_of_day)
        trend = math.sin(i / 12) * 15
        noise = _seasonal_noise(i)

        aqi_val = base * diurnal + trend + noise
        aqi_val = max(15, round(aqi_val))

        pm25 = round(aqi_val * 0.39, 1)
        pm10 = round(aqi_val * 0.63, 1)

        series.append({
            "hour": f"{hour_of_day:02d}:00",
            "aqi": aqi_val,
            "pm25": pm25,
            "pm10": pm10,
        })
    return series


def forecast_historical_series(city: str, start: datetime, end: datetime) -> List[Dict]:
    base = get_base_aqi(city)
    total_hours = max(int((end - start).total_seconds() // 3600), 1)
    series = []
    for h in range(total_hours):
        ts = start + timedelta(hours=h)
        diurnal = _diurnal_factor(ts.hour)
        day_drift = math.sin(h / 36) * 25
        noise = random.uniform(-18, 18)

        aqi_val = base * diurnal + day_drift + noise
        aqi_val = max(15, round(aqi_val))

        series.append({
            "hour": ts.strftime("%Y-%m-%d %H:%M"),
            "aqi": aqi_val,
            "pm25": round(aqi_val * 0.39, 1),
        })
    return series


def get_current_reading(city: str) -> Dict:
    base = get_base_aqi(city)
    hour_of_day = datetime.utcnow().hour
    diurnal = _diurnal_factor(hour_of_day)
    aqi_val = max(15, round(base * diurnal + random.uniform(-10, 10)))

    return {
        "aqi": aqi_val,
        "pm25": round(aqi_val * 0.39, 1),
        "pm10": round(aqi_val * 0.63, 1),
        "no2": round(aqi_val * 0.26, 1),
        "so2": round(aqi_val * 0.065, 1),
        "co": round(aqi_val * 0.0096, 2),
        "o3": round(aqi_val * 0.18, 1),
        "temperature": round(28 + random.uniform(-4, 6), 1),
        "humidity": round(55 + random.uniform(-15, 20), 1),
        "wind_speed": round(6 + random.uniform(-3, 6), 1),
        "wind_direction": random.choice(["N", "NE", "NW", "S", "SE", "SW", "E", "W"]),
        "updated_at": datetime.utcnow(),
    }


def generate_heatmap_grid(
    city: str,
    center_lat: float,
    center_lng: float,
    rows: int = 8,
    cols: int = 8,
) -> List[Dict]:
    base = get_base_aqi(city)
    lat_span, lng_span = 0.12, 0.18
    cell_h, cell_w = lat_span / rows, lng_span / cols

    cells = []
    for r in range(rows):
        for c in range(cols):
            dy = (r - rows / 2) / (rows / 2)
            dx = (c - cols / 2) / (cols / 2)
            dist = math.sqrt(dx * dx + dy * dy)

            aqi_val = base + (240 - base) * 0.3 - dist * 80 + random.uniform(-30, 30)
            aqi_val = max(20, min(480, round(aqi_val)))

            south = center_lat - lat_span / 2 + r * cell_h
            north = south + cell_h
            west = center_lng - lng_span / 2 + c * cell_w
            east = west + cell_w

            cells.append({
                "id": f"{r}-{c}",
                "bounds": [[south, west], [north, east]],
                "aqi": aqi_val,
            })
    return cells


def aqi_category(aqi: float) -> Dict:
    if aqi <= 50:
        return {"label": "Good", "color": "#22c55e"}
    if aqi <= 100:
        return {"label": "Satisfactory", "color": "#84cc16"}
    if aqi <= 200:
        return {"label": "Moderate", "color": "#eab308"}
    if aqi <= 300:
        return {"label": "Poor", "color": "#f97316"}
    if aqi <= 400:
        return {"label": "Very Poor", "color": "#ef4444"}
    return {"label": "Severe", "color": "#7f1d1d"}


def predict_next_hour(current_aqi: float, wind_speed: float, hour_of_day: int) -> float:
    diurnal = _diurnal_factor((hour_of_day + 1) % 24)
    wind_decay = max(0.85, 1 - (wind_speed / 100))
    predicted = current_aqi * diurnal * wind_decay + random.uniform(-5, 5)
    return max(15, round(predicted))