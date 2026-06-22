from datetime import datetime, timedelta
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/enforcement", tags=["enforcement"])

MOCK_VIOLATIONS = [
    {"location": "Anand Vihar Bus Terminal", "location_lat": 28.6462, "location_lng": 77.3159,
     "violation_type": "Vehicular", "priority": "High", "risk_score": 94,
     "recommended_action": "Deploy mobile emission testing unit", "inspector": "Team Alpha",
     "status": "Pending", "aqi_impact": 18},
    {"location": "Okhla Industrial Area Ph-2", "location_lat": 28.5355, "location_lng": 77.2731,
     "violation_type": "Industrial", "priority": "High", "risk_score": 91,
     "recommended_action": "Issue show-cause notice + factory inspection", "inspector": "Team Beta",
     "status": "Active", "aqi_impact": 22},
    {"location": "Punjabi Bagh Flyover Site", "location_lat": 28.6678, "location_lng": 77.1333,
     "violation_type": "Construction", "priority": "High", "risk_score": 88,
     "recommended_action": "Halt site — dust suppression violation", "inspector": "Unassigned",
     "status": "Pending", "aqi_impact": 14},
    {"location": "Rohini Sector 14 Dump", "location_lat": 28.7041, "location_lng": 77.1025,
     "violation_type": "Biomass", "priority": "Medium", "risk_score": 82,
     "recommended_action": "Clear waste pile, fine issued", "inspector": "Team Gamma",
     "status": "Resolved", "aqi_impact": 9},
    {"location": "Narela Industrial Cluster", "location_lat": 28.8550, "location_lng": 77.0940,
     "violation_type": "Industrial", "priority": "Medium", "risk_score": 79,
     "recommended_action": "Boiler inspection — excess SO2", "inspector": "Team Alpha",
     "status": "Active", "aqi_impact": 17},
    {"location": "Sarai Kale Khan Depot", "location_lat": 28.5921, "location_lng": 77.2512,
     "violation_type": "Vehicular", "priority": "Medium", "risk_score": 75,
     "recommended_action": "Overloaded trucks — PUC check", "inspector": "Unassigned",
     "status": "Pending", "aqi_impact": 11},
    {"location": "Dwarka Expressway Project", "location_lat": 28.5928, "location_lng": 77.0325,
     "violation_type": "Construction", "priority": "Low", "risk_score": 71,
     "recommended_action": "No green net hoarding — compliance notice", "inspector": "Team Beta",
     "status": "Active", "aqi_impact": 7},
    {"location": "Mayapuri Scrap Market", "location_lat": 28.6387, "location_lng": 77.1089,
     "violation_type": "Industrial", "priority": "Low", "risk_score": 68,
     "recommended_action": "Illegal metal burning — FIR filed", "inspector": "Team Gamma",
     "status": "Resolved", "aqi_impact": 5},
]


def _build_mock(city: str) -> List[dict]:
    now = datetime.utcnow()
    out = []
    for i, v in enumerate(MOCK_VIOLATIONS, start=1):
        out.append({
            "id": i, "city_id": city, **v,
            "notes": None,
            "reported_at": now - timedelta(hours=i),
            "resolved_at": now if v["status"] == "Resolved" else None,
            "created_at": now, "updated_at": now,
        })
    return out


@router.get("/violations", response_model=List[schemas.EnforcementResponse])
def get_violations(city: str = Query(...), status: str = Query("all"), db: Session = Depends(get_db)):
    query = db.query(models.EnforcementRecommendation).filter(
        models.EnforcementRecommendation.city_id == city
    )
    if status != "all":
        query = query.filter(models.EnforcementRecommendation.status == status.capitalize())
    rows = query.order_by(models.EnforcementRecommendation.risk_score.desc()).all()

    if rows:
        return rows

    mock = _build_mock(city)
    if status != "all":
        mock = [m for m in mock if m["status"].lower() == status.lower()]
    return [schemas.EnforcementResponse(**m) for m in mock]


@router.get("/hotspots", response_model=List[schemas.EnforcementHotspotResponse])
def get_hotspots(city: str = Query(...), db: Session = Depends(get_db)):
    rows = (
        db.query(models.EnforcementRecommendation)
        .filter(models.EnforcementRecommendation.city_id == city)
        .order_by(models.EnforcementRecommendation.risk_score.desc())
        .limit(10)
        .all()
    )
    if rows:
        return [
            schemas.EnforcementHotspotResponse(
                location=r.location, lat=r.location_lat, lng=r.location_lng,
                risk_score=r.risk_score, violation_type=r.violation_type, count=1,
            )
            for r in rows
        ]

    mock = _build_mock(city)
    return [
        schemas.EnforcementHotspotResponse(
            location=m["location"], lat=m["location_lat"], lng=m["location_lng"],
            risk_score=m["risk_score"], violation_type=m["violation_type"], count=1,
        )
        for m in mock
    ]


@router.get("/stats", response_model=schemas.EnforcementStatsResponse)
def get_stats(city: str = Query(...), db: Session = Depends(get_db)):
    rows = (
        db.query(models.EnforcementRecommendation)
        .filter(models.EnforcementRecommendation.city_id == city)
        .all()
    )
    if rows:
        return schemas.EnforcementStatsResponse(
            total=len(rows),
            pending=sum(1 for r in rows if r.status == "Pending"),
            active=sum(1 for r in rows if r.status == "Active"),
            resolved=sum(1 for r in rows if r.status == "Resolved"),
            high_priority=sum(1 for r in rows if r.priority == "High"),
        )

    mock = _build_mock(city)
    return schemas.EnforcementStatsResponse(
        total=len(mock),
        pending=sum(1 for m in mock if m["status"] == "Pending"),
        active=sum(1 for m in mock if m["status"] == "Active"),
        resolved=sum(1 for m in mock if m["status"] == "Resolved"),
        high_priority=sum(1 for m in mock if m["priority"] == "High"),
    )


@router.post("/violations", response_model=schemas.EnforcementResponse)
def create_violation(payload: schemas.EnforcementCreate, db: Session = Depends(get_db)):
    violation = models.EnforcementRecommendation(**payload.dict())
    db.add(violation)
    db.commit()
    db.refresh(violation)
    return violation


@router.patch("/violations/{violation_id}", response_model=schemas.EnforcementResponse)
def update_violation(violation_id: int, payload: schemas.EnforcementUpdate, db: Session = Depends(get_db)):
    violation = (
        db.query(models.EnforcementRecommendation)
        .filter(models.EnforcementRecommendation.id == violation_id)
        .first()
    )
    if not violation:
        raise HTTPException(status_code=404, detail="Violation not found")

    update_data = payload.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(violation, key, value)

    if update_data.get("status") == "Resolved":
        violation.resolved_at = datetime.utcnow()

    db.commit()
    db.refresh(violation)
    return violation