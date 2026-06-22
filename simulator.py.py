import math
import random
from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/simulator", tags=["simulator"])

BASE_AQI = 187.0
POPULATION = 12_000_000
SOURCE_WEIGHTS = {"traffic": 0.34, "construction": 0.18, "industrial": 0.28}

SCENARIO_TEMPLATES = [
    {"id": "odd_even", "label": "Odd-Even Traffic", "traffic_reduction": 35, "construction_reduction": 0,
     "industrial_reduction": 0, "description": "Alternate-day vehicle restriction"},
    {"id": "industry_shutdown", "label": "Industry Shutdown", "traffic_reduction": 0, "construction_reduction": 0,
     "industrial_reduction": 60, "description": "Temporary halt of high-emission industrial units"},
    {"id": "construction_ban", "label": "Construction Ban", "traffic_reduction": 0, "construction_reduction": 80,
     "industrial_reduction": 0, "description": "Citywide pause on construction activity"},
    {"id": "combined_response", "label": "Combined Response", "traffic_reduction": 30, "construction_reduction": 40,
     "industrial_reduction": 40, "description": "Balanced multi-sector intervention"},
    {"id": "emergency_action", "label": "Emergency Action", "traffic_reduction": 60, "construction_reduction": 70,
     "industrial_reduction": 80, "description": "Maximum intervention under severe AQI emergency"},
]

_SIMULATIONS: dict = {}
_NEXT_ID = 1


def _compute(traffic: float, construction: float, industrial: float) -> dict:
    reduction = (
        (traffic / 100) * SOURCE_WEIGHTS["traffic"]
        + (construction / 100) * SOURCE_WEIGHTS["construction"]
        + (industrial / 100) * SOURCE_WEIGHTS["industrial"]
    )
    aqi_after = round(BASE_AQI * (1 - reduction))
    aqi_reduction = BASE_AQI - aqi_after
    pct_reduction = round((aqi_reduction / BASE_AQI) * 100)
    population_protected = round(POPULATION * reduction * 0.7)

    forecast = []
    for i in range(48):
        base = BASE_AQI + math.sin(i / 5) * 30 + random.uniform(-7, 7)
        after = base * (1 - reduction)
        forecast.append({
            "hour": f"{i % 24:02d}:00",
            "before": round(base),
            "after": round(after),
        })

    return {
        "base_aqi": BASE_AQI,
        "simulated_aqi": aqi_after,
        "aqi_reduction": aqi_reduction,
        "pct_reduction": pct_reduction,
        "population_protected": population_protected,
        "forecast_data": forecast,
    }


@router.post("/run", response_model=schemas.SimulationResponse)
def run_simulation(payload: schemas.SimulationRequest, db: Session = Depends(get_db)):
    global _NEXT_ID

    result = _compute(
        payload.traffic_reduction, payload.construction_reduction, payload.industrial_reduction
    )

    scenario = models.SimulationScenario(
        city_id=payload.city,
        name=payload.name or "Custom Simulation",
        description=None,
        traffic_reduction=payload.traffic_reduction,
        construction_reduction=payload.construction_reduction,
        industrial_reduction=payload.industrial_reduction,
        base_aqi=result["base_aqi"],
        simulated_aqi=result["simulated_aqi"],
        aqi_reduction=result["aqi_reduction"],
        pct_reduction=result["pct_reduction"],
        population_protected=result["population_protected"],
        forecast_data=result["forecast_data"],
        status="completed",
        run_by="system",
    )
    db.add(scenario)
    db.commit()
    db.refresh(scenario)

    return schemas.SimulationResponse(
        id=scenario.id, city_id=scenario.city_id, name=scenario.name,
        traffic_reduction=scenario.traffic_reduction,
        construction_reduction=scenario.construction_reduction,
        industrial_reduction=scenario.industrial_reduction,
        base_aqi=scenario.base_aqi, simulated_aqi=scenario.simulated_aqi,
        aqi_reduction=scenario.aqi_reduction, pct_reduction=scenario.pct_reduction,
        population_protected=scenario.population_protected,
        forecast_data=scenario.forecast_data, status=scenario.status,
        created_at=scenario.created_at,
    )


@router.get("/scenarios", response_model=List[schemas.SimulationScenarioTemplate])
def get_scenarios():
    return [schemas.SimulationScenarioTemplate(**s) for s in SCENARIO_TEMPLATES]


@router.get("/result/{simulation_id}", response_model=schemas.SimulationResponse)
def get_result(simulation_id: int, db: Session = Depends(get_db)):
    scenario = (
        db.query(models.SimulationScenario)
        .filter(models.SimulationScenario.id == simulation_id)
        .first()
    )
    if not scenario:
        raise HTTPException(status_code=404, detail="Simulation result not found")

    return schemas.SimulationResponse(
        id=scenario.id, city_id=scenario.city_id, name=scenario.name,
        traffic_reduction=scenario.traffic_reduction,
        construction_reduction=scenario.construction_reduction,
        industrial_reduction=scenario.industrial_reduction,
        base_aqi=scenario.base_aqi, simulated_aqi=scenario.simulated_aqi,
        aqi_reduction=scenario.aqi_reduction, pct_reduction=scenario.pct_reduction,
        population_protected=scenario.population_protected,
        forecast_data=scenario.forecast_data, status=scenario.status,
        created_at=scenario.created_at,
    )