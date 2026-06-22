import random
from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/attribution", tags=["attribution"])

DEFAULT_SOURCES = [
    {"source_type": "Vehicular", "contribution_pct": 34.0, "color_hex": "#f97316"},
    {"source_type": "Industrial", "contribution_pct": 28.0, "color_hex": "#ef4444"},
    {"source_type": "Construction", "contribution_pct": 18.0, "color_hex": "#eab308"},
    {"source_type": "Biomass Burning", "contribution_pct": 12.0, "color_hex": "#a855f7"},
    {"source_type": "Dust", "contribution_pct": 8.0, "color_hex": "#6b7280"},
]


@router.get("/sources", response_model=List[schemas.PollutionSourceResponse])
def get_sources(city: str = Query(...), db: Session = Depends(get_db)):
    rows = (
        db.query(models.PollutionSource)
        .filter(models.PollutionSource.city_id == city)
        .order_by(models.PollutionSource.date.desc())
        .limit(10)
        .all()
    )
    if rows:
        return rows

    now = datetime.utcnow()
    return [
        schemas.PollutionSourceResponse(
            id=i + 1, city_id=city, source_type=s["source_type"],
            contribution_pct=s["contribution_pct"],
            aqi_impact=round(s["contribution_pct"] * 1.8, 1),
            color_hex=s["color_hex"], date=now, created_at=now,
        )
        for i, s in enumerate(DEFAULT_SOURCES)
    ]


@router.get("/breakdown", response_model=schemas.AttributionBreakdownResponse)
def get_breakdown(city: str = Query(...), date: Optional[str] = Query(None), db: Session = Depends(get_db)):
    target_date = date or datetime.utcnow().strftime("%Y-%m-%d")

    rows = (
        db.query(models.PollutionSource)
        .filter(models.PollutionSource.city_id == city)
        .all()
    )
    if rows:
        return schemas.AttributionBreakdownResponse(date=target_date, sources=rows)

    now = datetime.utcnow()
    sources = [
        schemas.PollutionSourceResponse(
            id=i + 1, city_id=city, source_type=s["source_type"],
            contribution_pct=round(s["contribution_pct"] + random.uniform(-3, 3), 1),
            aqi_impact=round(s["contribution_pct"] * 1.8, 1),
            color_hex=s["color_hex"], date=now, created_at=now,
        )
        for i, s in enumerate(DEFAULT_SOURCES)
    ]
    return schemas.AttributionBreakdownResponse(date=target_date, sources=sources)


@router.get("/wind-trajectory", response_model=schemas.WindTrajectoryResponse)
def get_wind_trajectory(city: str = Query(...)):
    base_lat, base_lng = 28.6139, 77.2090
    points = []
    lat, lng = base_lat - 0.15, base_lng - 0.2
    for i in range(12):
        lat += random.uniform(0.01, 0.025)
        lng += random.uniform(0.015, 0.03)
        points.append({"lat": round(lat, 4), "lng": round(lng, 4), "intensity": round(random.uniform(0.3, 1.0), 2)})

    return schemas.WindTrajectoryResponse(
        city_id=city, points=points, direction="NW", speed=8.4,
    )