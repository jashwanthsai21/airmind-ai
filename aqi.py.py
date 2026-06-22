import math
import random
from datetime import datetime, timedelta
from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/aqi", tags=["aqi"])

BASE_AQI_BY_CITY = {
    "delhi": 187, "mumbai": 112, "bangalore": 95, "hyderabad": 121,
    "chennai": 105, "kolkata": 165, "pune": 98, "ahmedabad": 142,
}

CITY_COORDS = {
    "delhi": (28.6139, 77.2090), "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946), "hyderabad": (17.3850, 78.4867),
    "chennai": (13.0827, 80.2707), "kolkata": (22.5726, 88.3639),
    "pune": (18.5204, 73.8567), "ahmedabad": (23.0225, 72.5714),
}


def _base_aqi(city: str) -> float:
    return BASE_AQI_BY_CITY.get(city, 150)


@router.get("/current", response_model=schemas.AQICurrentResponse)
def get_current_aqi(city: str = Query(...), db: Session = Depends(get_db)):
    latest = (
        db.query(models.AQIReading)
        .filter(models.AQIReading.city_id == city, models.AQIReading.is_forecast == False)
        .order_by(models.AQIReading.recorded_at.desc())
        .first()
    )
    if latest:
        return schemas.AQICurrentResponse(
            aqi=latest.aqi, pm25=latest.pm25, pm10=latest.pm10, no2=latest.no2,
            so2=latest.so2, co=latest.co, o3=latest.o3, temperature=latest.temperature,
            humidity=latest.humidity, wind_speed=latest.wind_speed,
            wind_direction=latest.wind_direction, updated_at=latest.recorded_at,
        )

    base = _base_aqi(city)
    return schemas.AQICurrentResponse(
        aqi=base, pm25=round(base * 0.39, 1), pm10=round(base * 0.63, 1),
        no2=round(base * 0.26, 1), so2=round(base * 0.065, 1), co=round(base * 0.0096, 2),
        o3=round(base * 0.18, 1), temperature=31.0, humidity=58.0,
        wind_speed=8.4, wind_direction="NW", updated_at=datetime.utcnow(),
    )


@router.get("/forecast", response_model=List[schemas.AQIForecastPoint])
def get_forecast(city: str = Query(...), hours: int = Query(48, ge=1, le=168), db: Session = Depends(get_db)):
    forecasts = (
        db.query(models.AQIReading)
        .filter(models.AQIReading.city_id == city, models.AQIReading.is_forecast == True)
        .order_by(models.AQIReading.forecast_hour.asc())
        .limit(hours)
        .all()
    )
    if forecasts:
        return [
            schemas.AQIForecastPoint(hour=f"{f.forecast_hour:02d}:00", aqi=f.aqi, pm25=f.pm25)
            for f in forecasts
        ]

    base = _base_aqi(city)
    points = []
    for i in range(hours):
        val = base + math.sin(i / 3) * 60 + random.uniform(-15, 15)
        val = max(20, round(val))
        pm25 = round(val * 0.39, 1)
        points.append(schemas.AQIForecastPoint(hour=f"{i % 24:02d}:00", aqi=val, pm25=pm25))
    return points


@router.get("/historical", response_model=List[schemas.AQIForecastPoint])
def get_historical(
    city: str = Query(...),
    start: str = Query(...),
    end: str = Query(...),
    db: Session = Depends(get_db),
):
    try:
        start_dt = datetime.fromisoformat(start)
        end_dt = datetime.fromisoformat(end)
    except ValueError:
        start_dt = datetime.utcnow() - timedelta(days=7)
        end_dt = datetime.utcnow()

    readings = (
        db.query(models.AQIReading)
        .filter(
            models.AQIReading.city_id == city,
            models.AQIReading.is_forecast == False,
            models.AQIReading.recorded_at >= start_dt,
            models.AQIReading.recorded_at <= end_dt,
        )
        .order_by(models.AQIReading.recorded_at.asc())
        .all()
    )
    if readings:
        return [
            schemas.AQIForecastPoint(hour=r.recorded_at.strftime("%Y-%m-%d %H:%M"), aqi=r.aqi, pm25=r.pm25)
            for r in readings
        ]

    base = _base_aqi(city)
    days = max((end_dt - start_dt).days, 1)
    points = []
    for d in range(days * 24):
        val = base + math.sin(d / 12) * 50 + random.uniform(-20, 20)
        val = max(20, round(val))
        ts = (start_dt + timedelta(hours=d)).strftime("%Y-%m-%d %H:%M")
        points.append(schemas.AQIForecastPoint(hour=ts, aqi=val, pm25=round(val * 0.39, 1)))
    return points


@router.get("/heatmap", response_model=List[schemas.AQIHeatmapCell])
def get_heatmap(city: str = Query(...), rows: int = 8, cols: int = 8):
    lat, lng = CITY_COORDS.get(city, (28.6139, 77.2090))
    base = _base_aqi(city)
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

            south = lat - lat_span / 2 + r * cell_h
            north = south + cell_h
            west = lng - lng_span / 2 + c * cell_w
            east = west + cell_w

            cells.append(
                schemas.AQIHeatmapCell(
                    id=f"{r}-{c}",
                    bounds=[[south, west], [north, east]],
                    aqi=aqi_val,
                )
            )
    return cells


@router.get("/stations", response_model=List[schemas.AQIStationResponse])
def get_stations(city: str = Query(...), db: Session = Depends(get_db)):
    lat, lng = CITY_COORDS.get(city, (28.6139, 77.2090))
    base = _base_aqi(city)

    rows = (
        db.query(models.AQIReading)
        .filter(models.AQIReading.city_id == city, models.AQIReading.is_forecast == False)
        .order_by(models.AQIReading.recorded_at.desc())
        .limit(10)
        .all()
    )
    if rows:
        return [
            schemas.AQIStationResponse(
                id=r.id, name=r.station_name, lat=r.station_lat, lng=r.station_lng,
                aqi=r.aqi, pm25=r.pm25, pm10=r.pm10, status="Online", recorded_at=r.recorded_at,
            )
            for r in rows
        ]

    names = ["Central Monitor", "North Zone", "South Zone", "East Corridor", "West Sector"]
    offsets = [(0, 0), (0.025, 0.02), (-0.018, -0.01), (0.005, 0.03), (0.002, -0.025)]
    stations = []
    for i, (name, (dlat, dlng)) in enumerate(zip(names, offsets), start=1):
        aqi_val = max(20, round(base + random.uniform(-25, 25)))
        stations.append(
            schemas.AQIStationResponse(
                id=i, name=name, lat=lat + dlat, lng=lng + dlng, aqi=aqi_val,
                pm25=round(aqi_val * 0.39, 1), pm10=round(aqi_val * 0.63, 1),
                status="Online", recorded_at=datetime.utcnow(),
            )
        )
    return stations