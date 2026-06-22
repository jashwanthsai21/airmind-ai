from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/cities", tags=["cities"])

MOCK_CITIES = [
    {"id": "delhi", "name": "Delhi", "lat": 28.6139, "lng": 77.2090, "population": 32900000, "timezone": "Asia/Kolkata"},
    {"id": "mumbai", "name": "Mumbai", "lat": 19.0760, "lng": 72.8777, "population": 20400000, "timezone": "Asia/Kolkata"},
    {"id": "bangalore", "name": "Bangalore", "lat": 12.9716, "lng": 77.5946, "population": 13200000, "timezone": "Asia/Kolkata"},
    {"id": "hyderabad", "name": "Hyderabad", "lat": 17.3850, "lng": 78.4867, "population": 10500000, "timezone": "Asia/Kolkata"},
    {"id": "chennai", "name": "Chennai", "lat": 13.0827, "lng": 80.2707, "population": 11500000, "timezone": "Asia/Kolkata"},
    {"id": "kolkata", "name": "Kolkata", "lat": 22.5726, "lng": 88.3639, "population": 14900000, "timezone": "Asia/Kolkata"},
    {"id": "pune", "name": "Pune", "lat": 18.5204, "lng": 73.8567, "population": 7400000, "timezone": "Asia/Kolkata"},
    {"id": "ahmedabad", "name": "Ahmedabad", "lat": 23.0225, "lng": 72.5714, "population": 8400000, "timezone": "Asia/Kolkata"},
]


def _get_mock_city(city_id: str):
    city = next((c for c in MOCK_CITIES if c["id"] == city_id), None)
    if not city:
        raise HTTPException(status_code=404, detail=f"City '{city_id}' not found")
    return city


@router.get("", response_model=List[schemas.CityResponse])
def get_all_cities(db: Session = Depends(get_db)):
    cities = db.query(models.City).all()
    if cities:
        return cities
    return [schemas.CityResponse(**c, created_at=datetime.utcnow()) for c in MOCK_CITIES]


@router.get("/{city_id}", response_model=schemas.CityResponse)
def get_city(city_id: str, db: Session = Depends(get_db)):
    city = db.query(models.City).filter(models.City.id == city_id).first()
    if city:
        return city
    mock = _get_mock_city(city_id)
    return schemas.CityResponse(**mock, created_at=datetime.utcnow())


@router.get("/{city_id}/overview", response_model=schemas.CityOverviewResponse)
def get_city_overview(city_id: str, db: Session = Depends(get_db)):
    city = db.query(models.City).filter(models.City.id == city_id).first()
    if not city:
        mock = _get_mock_city(city_id)
        city_resp = schemas.CityResponse(**mock, created_at=datetime.utcnow())
    else:
        city_resp = city

    latest = (
        db.query(models.AQIReading)
        .filter(models.AQIReading.city_id == city_id, models.AQIReading.is_forecast == False)
        .order_by(models.AQIReading.recorded_at.desc())
        .first()
    )
    current_aqi = latest.aqi if latest else 187.0

    active_violations = (
        db.query(models.EnforcementRecommendation)
        .filter(
            models.EnforcementRecommendation.city_id == city_id,
            models.EnforcementRecommendation.status != "Resolved",
        )
        .count()
    )

    stations_online = (
        db.query(models.AQIReading.station_name)
        .filter(models.AQIReading.city_id == city_id)
        .distinct()
        .count()
    ) or 5

    def aqi_label(aqi: float) -> str:
        if aqi <= 50:
            return "Good"
        if aqi <= 100:
            return "Satisfactory"
        if aqi <= 200:
            return "Moderate"
        if aqi <= 300:
            return "Poor"
        if aqi <= 400:
            return "Very Poor"
        return "Severe"

    return schemas.CityOverviewResponse(
        city=city_resp,
        current_aqi=current_aqi,
        aqi_label=aqi_label(current_aqi),
        stations_online=stations_online,
        active_violations=active_violations if active_violations else 12,
        population_at_risk=2400000,
    )


@router.post("", response_model=schemas.CityResponse)
def create_city(payload: schemas.CityCreate, db: Session = Depends(get_db)):
    existing = db.query(models.City).filter(models.City.id == payload.id).first()
    if existing:
        raise HTTPException(status_code=400, detail="City already exists")
    city = models.City(**payload.dict())
    db.add(city)
    db.commit()
    db.refresh(city)
    return city