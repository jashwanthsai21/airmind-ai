import random
from datetime import datetime
from typing import List, Dict, Optional

DEFAULT_SOURCE_PROFILE = {
    "Vehicular": {"base_pct": 34.0, "color": "#f97316", "volatility": 4.0},
    "Industrial": {"base_pct": 28.0, "color": "#ef4444", "volatility": 3.0},
    "Construction": {"base_pct": 18.0, "color": "#eab308", "volatility": 5.0},
    "Biomass Burning": {"base_pct": 12.0, "color": "#a855f7", "volatility": 6.0},
    "Dust": {"base_pct": 8.0, "color": "#6b7280", "volatility": 2.0},
}

CITY_PROFILE_OVERRIDES = {
    "delhi": {"Vehicular": 36.0, "Industrial": 26.0, "Construction": 20.0, "Biomass Burning": 12.0, "Dust": 6.0},
    "mumbai": {"Vehicular": 38.0, "Industrial": 22.0, "Construction": 16.0, "Biomass Burning": 6.0, "Dust": 18.0},
    "bangalore": {"Vehicular": 42.0, "Industrial": 18.0, "Construction": 22.0, "Biomass Burning": 6.0, "Dust": 12.0},
    "hyderabad": {"Vehicular": 40.0, "Industrial": 20.0, "Construction": 20.0, "Biomass Burning": 8.0, "Dust": 12.0},
    "chennai": {"Vehicular": 35.0, "Industrial": 24.0, "Construction": 16.0, "Biomass Burning": 7.0, "Dust": 18.0},
    "kolkata": {"Vehicular": 32.0, "Industrial": 30.0, "Construction": 14.0, "Biomass Burning": 16.0, "Dust": 8.0},
    "pune": {"Vehicular": 37.0, "Industrial": 19.0, "Construction": 22.0, "Biomass Burning": 9.0, "Dust": 13.0},
    "ahmedabad": {"Vehicular": 33.0, "Industrial": 32.0, "Construction": 17.0, "Biomass Burning": 10.0, "Dust": 8.0},
}


def get_source_weights(city: str) -> Dict[str, float]:
    overrides = CITY_PROFILE_OVERRIDES.get(city)
    if overrides:
        return overrides
    return {k: v["base_pct"] for k, v in DEFAULT_SOURCE_PROFILE.items()}


def compute_attribution(city: str, date: Optional[datetime] = None) -> List[Dict]:
    weights = get_source_weights(city)
    date = date or datetime.utcnow()

    raw_values = {}
    for source, base_pct in weights.items():
        volatility = DEFAULT_SOURCE_PROFILE.get(source, {}).get("volatility", 4.0)
        noise = random.uniform(-volatility, volatility)
        raw_values[source] = max(1.0, base_pct + noise)

    total = sum(raw_values.values())
    normalized = {k: round((v / total) * 100, 1) for k, v in raw_values.items()}

    results = []
    for source, pct in normalized.items():
        color = DEFAULT_SOURCE_PROFILE.get(source, {}).get("color", "#6b7280")
        aqi_impact = round(pct * 1.8, 1)
        results.append({
            "source_type": source,
            "contribution_pct": pct,
            "aqi_impact": aqi_impact,
            "color_hex": color,
            "date": date,
        })

    results.sort(key=lambda r: r["contribution_pct"], reverse=True)
    return results


def compute_wind_trajectory(city: str, base_lat: float, base_lng: float) -> Dict:
    directions = {
        "N": (0.025, 0.0), "NE": (0.018, 0.018), "E": (0.0, 0.025),
        "SE": (-0.018, 0.018), "S": (-0.025, 0.0), "SW": (-0.018, -0.018),
        "W": (0.0, -0.025), "NW": (0.018, -0.018),
    }
    direction = random.choice(list(directions.keys()))
    speed = round(random.uniform(4.0, 14.0), 1)
    dlat, dlng = directions[direction]

    points = []
    lat, lng = base_lat - dlat * 4, base_lng - dlng * 4
    for i in range(12):
        lat += dlat * random.uniform(0.6, 1.2)
        lng += dlng * random.uniform(0.6, 1.2)
        intensity = round(max(0.1, 1.0 - i * 0.07 + random.uniform(-0.05, 0.05)), 2)
        points.append({"lat": round(lat, 4), "lng": round(lng, 4), "intensity": intensity})

    return {
        "city_id": city,
        "points": points,
        "direction": direction,
        "speed": speed,
    }


def estimate_source_aqi_contribution(total_aqi: float, source_pct: float) -> float:
    return round(total_aqi * (source_pct / 100), 1)


def rank_sources_by_impact(attribution: List[Dict]) -> List[Dict]:
    return sorted(attribution, key=lambda r: r["aqi_impact"], reverse=True)


def compute_breakdown_for_period(city: str, dates: List[datetime]) -> List[Dict]:
    breakdown = []
    for d in dates:
        sources = compute_attribution(city, d)
        breakdown.append({
            "date": d.strftime("%Y-%m-%d"),
            "sources": sources,
        })
    return breakdown