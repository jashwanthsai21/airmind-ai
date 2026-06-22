import math
import random
from datetime import datetime
from typing import Dict, List, Optional

BASE_AQI_BY_CITY = {
    "delhi": 187.0, "mumbai": 112.0, "bangalore": 95.0, "hyderabad": 121.0,
    "chennai": 105.0, "kolkata": 165.0, "pune": 98.0, "ahmedabad": 142.0,
}

POPULATION_BY_CITY = {
    "delhi": 32_900_000, "mumbai": 20_400_000, "bangalore": 13_200_000,
    "hyderabad": 10_500_000, "chennai": 11_500_000, "kolkata": 14_900_000,
    "pune": 7_400_000, "ahmedabad": 8_400_000,
}

SOURCE_WEIGHTS = {
    "traffic": 0.34,
    "construction": 0.18,
    "industrial": 0.28,
}

SCENARIO_TEMPLATES = [
    {"id": "odd_even", "label": "Odd-Even Traffic", "traffic_reduction": 35,
     "construction_reduction": 0, "industrial_reduction": 0,
     "description": "Alternate-day vehicle restriction"},
    {"id": "industry_shutdown", "label": "Industry Shutdown", "traffic_reduction": 0,
     "construction_reduction": 0, "industrial_reduction": 60,
     "description": "Temporary halt of high-emission industrial units"},
    {"id": "construction_ban", "label": "Construction Ban", "traffic_reduction": 0,
     "construction_reduction": 80, "industrial_reduction": 0,
     "description": "Citywide pause on construction activity"},
    {"id": "combined_response", "label": "Combined Response", "traffic_reduction": 30,
     "construction_reduction": 40, "industrial_reduction": 40,
     "description": "Balanced multi-sector intervention"},
    {"id": "emergency_action", "label": "Emergency Action", "traffic_reduction": 60,
     "construction_reduction": 70, "industrial_reduction": 80,
     "description": "Maximum intervention under severe AQI emergency"},
]


def get_base_aqi(city: str) -> float:
    return BASE_AQI_BY_CITY.get(city, 150.0)


def get_population(city: str) -> int:
    return POPULATION_BY_CITY.get(city, 10_000_000)


def compute_reduction_factor(
    traffic_pct: float,
    construction_pct: float,
    industrial_pct: float,
) -> float:
    return (
        (traffic_pct / 100) * SOURCE_WEIGHTS["traffic"]
        + (construction_pct / 100) * SOURCE_WEIGHTS["construction"]
        + (industrial_pct / 100) * SOURCE_WEIGHTS["industrial"]
    )


def compute_aqi_impact(
    city: str,
    traffic_pct: float,
    construction_pct: float,
    industrial_pct: float,
) -> Dict:
    base_aqi = get_base_aqi(city)
    reduction = compute_reduction_factor(traffic_pct, construction_pct, industrial_pct)
    reduction = min(reduction, 0.95)

    aqi_after = round(base_aqi * (1 - reduction))
    aqi_reduction = round(base_aqi - aqi_after, 1)
    pct_reduction = round((aqi_reduction / base_aqi) * 100) if base_aqi else 0

    population = get_population(city)
    population_protected = round(population * reduction * 0.7)

    return {
        "base_aqi": base_aqi,
        "simulated_aqi": aqi_after,
        "aqi_reduction": aqi_reduction,
        "pct_reduction": pct_reduction,
        "population_protected": population_protected,
        "reduction_factor": round(reduction, 4),
    }


def generate_comparison_forecast(
    city: str,
    traffic_pct: float,
    construction_pct: float,
    industrial_pct: float,
    hours: int = 48,
) -> List[Dict]:
    base_aqi = get_base_aqi(city)
    reduction = min(compute_reduction_factor(traffic_pct, construction_pct, industrial_pct), 0.95)

    forecast = []
    for i in range(hours):
        before = base_aqi + math.sin(i / 5) * 30 + random.uniform(-7, 7)
        before = max(15, before)
        after = before * (1 - reduction)
        after = max(10, after)

        forecast.append({
            "hour": f"{i % 24:02d}:00",
            "before": round(before),
            "after": round(after),
        })
    return forecast


def breakdown_by_source(
    city: str,
    traffic_pct: float,
    construction_pct: float,
    industrial_pct: float,
) -> List[Dict]:
    base_aqi = get_base_aqi(city)
    sources = [
        {"source": "Vehicular", "weight": SOURCE_WEIGHTS["traffic"], "cut": traffic_pct, "color": "#f97316"},
        {"source": "Construction", "weight": SOURCE_WEIGHTS["construction"], "cut": construction_pct, "color": "#eab308"},
        {"source": "Industrial", "weight": SOURCE_WEIGHTS["industrial"], "cut": industrial_pct, "color": "#ef4444"},
    ]

    results = []
    for s in sources:
        saved = round(base_aqi * s["weight"] * (s["cut"] / 100), 1)
        results.append({
            "source": s["source"],
            "base_contribution_pct": round(s["weight"] * 100, 1),
            "reduction_applied_pct": s["cut"],
            "aqi_points_saved": saved,
            "color": s["color"],
        })
    return results


def get_scenario_templates() -> List[Dict]:
    return SCENARIO_TEMPLATES


def get_scenario_by_id(scenario_id: str) -> Optional[Dict]:
    return next((s for s in SCENARIO_TEMPLATES if s["id"] == scenario_id), None)


def run_full_simulation(
    city: str,
    traffic_pct: float,
    construction_pct: float,
    industrial_pct: float,
) -> Dict:
    impact = compute_aqi_impact(city, traffic_pct, construction_pct, industrial_pct)
    forecast = generate_comparison_forecast(city, traffic_pct, construction_pct, industrial_pct)
    breakdown = breakdown_by_source(city, traffic_pct, construction_pct, industrial_pct)

    return {
        **impact,
        "forecast_data": forecast,
        "source_breakdown": breakdown,
        "traffic_reduction": traffic_pct,
        "construction_reduction": construction_pct,
        "industrial_reduction": industrial_pct,
        "city_id": city,
        "computed_at": datetime.utcnow(),
    }