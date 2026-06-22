from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/citizen", tags=["citizen"])

ADVISORIES = {
    "en": {
        "Good": {"headline": "Air quality is good.", "risk_level": "Very Low",
                  "recs": ["Enjoy outdoor activities.", "Windows can be kept open.", "No special precautions needed."]},
        "Satisfactory": {"headline": "Air is satisfactory.", "risk_level": "Low",
                          "recs": ["Sensitive groups should limit prolonged outdoor exertion.", "Keep windows open during cooler hours."]},
        "Moderate": {"headline": "Moderate pollution levels.", "risk_level": "Moderate",
                     "recs": ["Reduce prolonged outdoor activity.", "Wear an N95 mask outdoors.",
                              "Keep windows closed during peak hours (8-10 AM, 6-9 PM).", "Use air purifiers indoors."]},
        "Poor": {"headline": "Poor air quality today.", "risk_level": "High",
                 "recs": ["Avoid outdoor exercise.", "Wear N95/N99 mask at all times outdoors.",
                          "Children & elderly must stay indoors.", "Run air purifier on high.", "Seal gaps in doors and windows."]},
        "Very Poor": {"headline": "Very poor air - health risk.", "risk_level": "Very High",
                       "recs": ["Stay indoors completely.", "Do not open windows.", "Wear mask even indoors if no purifier.",
                                "Avoid cooking on open flame.", "Postpone non-essential travel."]},
        "Severe": {"headline": "SEVERE - health emergency.", "risk_level": "Critical",
                   "recs": ["Do not go outdoors under any circumstances.", "Seal all ventilation.",
                            "Keep N99 respirators on indoors if at-risk.", "Contact health helpline if respiratory distress.",
                            "Schools and outdoor gatherings should be cancelled."]},
    }
}


def _aqi_level(aqi: float) -> str:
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


@router.get("/advisory", response_model=schemas.CitizenAdvisoryResponse)
def get_advisory(
    city: str = Query(...),
    aqi_level: Optional[float] = Query(None, alias="aqi_level"),
    lang: str = Query("en"),
):
    aqi_val = aqi_level if aqi_level is not None else 187.0
    level = _aqi_level(aqi_val)
    lang_data = ADVISORIES.get(lang, ADVISORIES["en"])
    t = lang_data.get(level, ADVISORIES["en"]["Moderate"])

    return schemas.CitizenAdvisoryResponse(
        city_id=city, aqi_level=level, language=lang,
        headline=t["headline"], recommendations=t["recs"],
        risk_level=t["risk_level"], aqi=aqi_val,
    )


@router.post("/report", response_model=schemas.CitizenReportResponse)
def submit_report(payload: schemas.CitizenReportCreate, db: Session = Depends(get_db)):
    now = datetime.utcnow()
    advisory = models.CitizenAdvisory(
        city_id=payload.city,
        aqi_level=_aqi_level(payload.aqi or 150),
        language="en",
        headline="Citizen-submitted pollution report",
        recommendations=[],
        risk_level=None,
        report_location=payload.location,
        report_description=payload.description,
        report_type=payload.type,
        report_aqi=payload.aqi,
        report_submitted_at=now,
        is_report=True,
    )
    db.add(advisory)
    db.commit()
    db.refresh(advisory)

    return schemas.CitizenReportResponse(
        id=advisory.id, city_id=advisory.city_id, location=advisory.report_location,
        description=advisory.report_description, report_type=advisory.report_type,
        aqi=advisory.report_aqi, submitted_at=advisory.report_submitted_at,
    )


@router.get("/reports", response_model=List[schemas.CitizenReportResponse])
def get_reports(city: str = Query(...), db: Session = Depends(get_db)):
    rows = (
        db.query(models.CitizenAdvisory)
        .filter(models.CitizenAdvisory.city_id == city, models.CitizenAdvisory.is_report == True)
        .order_by(models.CitizenAdvisory.report_submitted_at.desc())
        .all()
    )
    return [
        schemas.CitizenReportResponse(
            id=r.id, city_id=r.city_id, location=r.report_location or "",
            description=r.report_description or "", report_type=r.report_type or "Other",
            aqi=r.report_aqi, submitted_at=r.report_submitted_at,
        )
        for r in rows
    ]


@router.get("/alerts", response_model=List[schemas.CitizenAlertResponse])
def get_alerts(city: str = Query(...), db: Session = Depends(get_db)):
    rows = (
        db.query(models.CitizenAdvisory)
        .filter(models.CitizenAdvisory.city_id == city, models.CitizenAdvisory.is_report == False)
        .order_by(models.CitizenAdvisory.created_at.desc())
        .limit(10)
        .all()
    )
    if rows:
        return [
            schemas.CitizenAlertResponse(
                id=r.id, city_id=r.city_id, aqi_level=r.aqi_level,
                headline=r.headline, severity=r.risk_level or "Moderate",
                created_at=r.created_at,
            )
            for r in rows
        ]

    now = datetime.utcnow()
    return [
        schemas.CitizenAlertResponse(
            id=1, city_id=city, aqi_level="Very Poor",
            headline="Air quality expected to worsen overnight", severity="High", created_at=now,
        ),
        schemas.CitizenAlertResponse(
            id=2, city_id=city, aqi_level="Poor",
            headline="Avoid outdoor activity during morning peak hours", severity="Moderate", created_at=now,
        ),
    ]