"""
Mock datasets for AIRMIND AI - AQI monitoring and enforcement system.
Includes comprehensive data for Delhi, Mumbai, Bengaluru, and Hyderabad.
"""

from datetime import datetime, timedelta
import random

# ──────────────────────────────────────────────────────────────────────────────
# CITIES
# ──────────────────────────────────────────────────────────────────────────────

MOCK_CITIES = [
    {
        "id": "delhi",
        "name": "Delhi",
        "lat": 28.6139,
        "lng": 77.2090,
        "population": 32900000,
        "timezone": "Asia/Kolkata",
    },
    {
        "id": "mumbai",
        "name": "Mumbai",
        "lat": 19.0760,
        "lng": 72.8777,
        "population": 20400000,
        "timezone": "Asia/Kolkata",
    },
    {
        "id": "bangalore",
        "name": "Bangalore",
        "lat": 12.9716,
        "lng": 77.5946,
        "population": 13200000,
        "timezone": "Asia/Kolkata",
    },
    {
        "id": "hyderabad",
        "name": "Hyderabad",
        "lat": 17.3850,
        "lng": 78.4867,
        "population": 10500000,
        "timezone": "Asia/Kolkata",
    },
]

# ──────────────────────────────────────────────────────────────────────────────
# AQI READINGS BY CITY & SENSOR
# ──────────────────────────────────────────────────────────────────────────────

MOCK_AQI_READINGS = {
    "delhi": [
        {
            "station_name": "Central Monitor - Connaught Place",
            "station_lat": 28.6262,
            "station_lng": 77.1899,
            "aqi": 187,
            "pm25": 72.4,
            "pm10": 118.3,
            "no2": 48.6,
            "so2": 12.2,
            "co": 1.8,
            "o3": 33.7,
            "temperature": 28.5,
            "humidity": 62,
            "wind_speed": 5.2,
            "wind_direction": "NW",
        },
        {
            "station_name": "North Zone - Narela",
            "station_lat": 28.8550,
            "station_lng": 77.0940,
            "aqi": 210,
            "pm25": 88.1,
            "pm10": 134.2,
            "no2": 54.6,
            "so2": 13.6,
            "co": 2.1,
            "o3": 37.8,
            "temperature": 27.2,
            "humidity": 58,
            "wind_speed": 4.8,
            "wind_direction": "NE",
        },
        {
            "station_name": "South Zone - Sector 1 Dwarka",
            "station_lat": 28.5700,
            "station_lng": 77.1800,
            "aqi": 162,
            "pm25": 60.2,
            "pm10": 98.5,
            "no2": 42.1,
            "so2": 10.5,
            "co": 1.5,
            "o3": 29.2,
            "temperature": 29.1,
            "humidity": 65,
            "wind_speed": 6.1,
            "wind_direction": "SW",
        },
        {
            "station_name": "East Corridor - Ghaziabad Border",
            "station_lat": 28.6200,
            "station_lng": 77.3100,
            "aqi": 225,
            "pm25": 94.7,
            "pm10": 148.0,
            "no2": 58.5,
            "so2": 14.6,
            "co": 2.2,
            "o3": 40.5,
            "temperature": 26.8,
            "humidity": 60,
            "wind_speed": 4.2,
            "wind_direction": "E",
        },
    ],
    "mumbai": [
        {
            "station_name": "Gateway of India",
            "station_lat": 18.9520,
            "station_lng": 72.8347,
            "aqi": 112,
            "pm25": 43.7,
            "pm10": 70.6,
            "no2": 29.1,
            "so2": 7.3,
            "co": 1.1,
            "o3": 20.2,
            "temperature": 32.0,
            "humidity": 68,
            "wind_speed": 8.5,
            "wind_direction": "W",
        },
        {
            "station_name": "Bandra Worli Sealink",
            "station_lat": 19.0267,
            "station_lng": 72.8258,
            "aqi": 125,
            "pm25": 52.1,
            "pm10": 78.5,
            "no2": 32.5,
            "so2": 8.1,
            "co": 1.2,
            "o3": 22.5,
            "temperature": 31.5,
            "humidity": 66,
            "wind_speed": 7.9,
            "wind_direction": "NW",
        },
        {
            "station_name": "Worli Industrial Area",
            "station_lat": 19.0076,
            "station_lng": 72.8194,
            "aqi": 148,
            "pm25": 61.8,
            "pm10": 95.2,
            "no2": 38.4,
            "so2": 9.6,
            "co": 1.4,
            "o3": 26.6,
            "temperature": 30.8,
            "humidity": 70,
            "wind_speed": 6.5,
            "wind_direction": "E",
        },
    ],
    "bangalore": [
        {
            "station_name": "Vidhana Soudha",
            "station_lat": 12.9829,
            "station_lng": 77.5906,
            "aqi": 95,
            "pm25": 37.1,
            "pm10": 59.8,
            "no2": 24.7,
            "so2": 6.2,
            "co": 0.9,
            "o3": 17.1,
            "temperature": 26.3,
            "humidity": 72,
            "wind_speed": 7.2,
            "wind_direction": "W",
        },
        {
            "station_name": "Hebbagodi Industrial Area",
            "station_lat": 12.8456,
            "station_lng": 77.6789,
            "aqi": 118,
            "pm25": 49.2,
            "pm10": 74.1,
            "no2": 30.7,
            "so2": 7.7,
            "co": 1.2,
            "o3": 21.2,
            "temperature": 25.8,
            "humidity": 68,
            "wind_speed": 6.8,
            "wind_direction": "N",
        },
    ],
    "hyderabad": [
        {
            "station_name": "Charminar Area",
            "station_lat": 17.3611,
            "station_lng": 78.4734,
            "aqi": 121,
            "pm25": 50.4,
            "pm10": 76.5,
            "no2": 31.5,
            "so2": 7.9,
            "co": 1.2,
            "o3": 21.8,
            "temperature": 31.2,
            "humidity": 55,
            "wind_speed": 6.1,
            "wind_direction": "NW",
        },
        {
            "station_name": "Kukatpally Industrial Zone",
            "station_lat": 17.4912,
            "station_lng": 78.4342,
            "aqi": 156,
            "pm25": 65.2,
            "pm10": 98.7,
            "no2": 40.6,
            "so2": 10.2,
            "co": 1.5,
            "o3": 28.1,
            "temperature": 30.5,
            "humidity": 58,
            "wind_speed": 5.4,
            "wind_direction": "E",
        },
    ],
}

# ──────────────────────────────────────────────────────────────────────────────
# POLLUTION SOURCE ATTRIBUTION
# ──────────────────────────────────────────────────────────────────────────────

MOCK_POLLUTION_SOURCES = {
    "delhi": [
        {"source_type": "Vehicular", "contribution_pct": 36.0, "color_hex": "#f97316"},
        {"source_type": "Industrial", "contribution_pct": 26.0, "color_hex": "#ef4444"},
        {"source_type": "Construction", "contribution_pct": 20.0, "color_hex": "#eab308"},
        {"source_type": "Biomass Burning", "contribution_pct": 12.0, "color_hex": "#a855f7"},
        {"source_type": "Dust", "contribution_pct": 6.0, "color_hex": "#6b7280"},
    ],
    "mumbai": [
        {"source_type": "Vehicular", "contribution_pct": 38.0, "color_hex": "#f97316"},
        {"source_type": "Industrial", "contribution_pct": 22.0, "color_hex": "#ef4444"},
        {"source_type": "Construction", "contribution_pct": 16.0, "color_hex": "#eab308"},
        {"source_type": "Biomass Burning", "contribution_pct": 6.0, "color_hex": "#a855f7"},
        {"source_type": "Dust", "contribution_pct": 18.0, "color_hex": "#6b7280"},
    ],
    "bangalore": [
        {"source_type": "Vehicular", "contribution_pct": 42.0, "color_hex": "#f97316"},
        {"source_type": "Industrial", "contribution_pct": 18.0, "color_hex": "#ef4444"},
        {"source_type": "Construction", "contribution_pct": 22.0, "color_hex": "#eab308"},
        {"source_type": "Biomass Burning", "contribution_pct": 6.0, "color_hex": "#a855f7"},
        {"source_type": "Dust", "contribution_pct": 12.0, "color_hex": "#6b7280"},
    ],
    "hyderabad": [
        {"source_type": "Vehicular", "contribution_pct": 40.0, "color_hex": "#f97316"},
        {"source_type": "Industrial", "contribution_pct": 20.0, "color_hex": "#ef4444"},
        {"source_type": "Construction", "contribution_pct": 20.0, "color_hex": "#eab308"},
        {"source_type": "Biomass Burning", "contribution_pct": 8.0, "color_hex": "#a855f7"},
        {"source_type": "Dust", "contribution_pct": 12.0, "color_hex": "#6b7280"},
    ],
}

# ──────────────────────────────────────────────────────────────────────────────
# ENFORCEMENT VIOLATIONS
# ──────────────────────────────────────────────────────────────────────────────

MOCK_ENFORCEMENT_VIOLATIONS = {
    "delhi": [
        {
            "location": "Anand Vihar Bus Terminal",
            "location_lat": 28.6462,
            "location_lng": 77.3159,
            "violation_type": "Vehicular",
            "priority": "High",
            "risk_score": 94,
            "recommended_action": "Deploy mobile emission testing unit",
            "inspector": "Team Alpha",
            "status": "Pending",
            "aqi_impact": 18,
        },
        {
            "location": "Okhla Industrial Area Ph-2",
            "location_lat": 28.5355,
            "location_lng": 77.2731,
            "violation_type": "Industrial",
            "priority": "High",
            "risk_score": 91,
            "recommended_action": "Issue show-cause notice + factory inspection",
            "inspector": "Team Beta",
            "status": "Active",
            "aqi_impact": 22,
        },
        {
            "location": "Punjabi Bagh Flyover Site",
            "location_lat": 28.6678,
            "location_lng": 77.1333,
            "violation_type": "Construction",
            "priority": "High",
            "risk_score": 88,
            "recommended_action": "Halt site — dust suppression violation",
            "inspector": "Unassigned",
            "status": "Pending",
            "aqi_impact": 14,
        },
        {
            "location": "Rohini Sector 14 Dump",
            "location_lat": 28.7041,
            "location_lng": 77.1025,
            "violation_type": "Biomass",
            "priority": "Medium",
            "risk_score": 82,
            "recommended_action": "Clear waste pile, fine issued",
            "inspector": "Team Gamma",
            "status": "Resolved",
            "aqi_impact": 9,
        },
        {
            "location": "Narela Industrial Cluster",
            "location_lat": 28.8550,
            "location_lng": 77.0940,
            "violation_type": "Industrial",
            "priority": "Medium",
            "risk_score": 79,
            "recommended_action": "Boiler inspection — excess SO₂",
            "inspector": "Team Alpha",
            "status": "Active",
            "aqi_impact": 17,
        },
    ],
    "mumbai": [
        {
            "location": "Mumbai Port Trust Dock Area",
            "location_lat": 18.9538,
            "location_lng": 72.8361,
            "violation_type": "Vehicular",
            "priority": "High",
            "risk_score": 86,
            "recommended_action": "Restrict heavy vehicle movement during peak hours",
            "inspector": "Coastal Team",
            "status": "Active",
            "aqi_impact": 12,
        },
        {
            "location": "Jawaharlal Nehru Port Industrial Estate",
            "location_lat": 19.0247,
            "location_lng": 72.9598,
            "violation_type": "Industrial",
            "priority": "High",
            "risk_score": 84,
            "recommended_action": "Emission testing for petroleum refineries",
            "inspector": "Industrial Task Force",
            "status": "Pending",
            "aqi_impact": 16,
        },
        {
            "location": "Worli Construction Zone",
            "location_lat": 19.0076,
            "location_lng": 72.8194,
            "violation_type": "Construction",
            "priority": "Medium",
            "risk_score": 75,
            "recommended_action": "Implement water spraying at construction sites",
            "inspector": "Team Mumbai",
            "status": "Active",
            "aqi_impact": 8,
        },
    ],
    "bangalore": [
        {
            "location": "Peenya Industrial Area",
            "location_lat": 13.0340,
            "station_lng": 77.5544,
            "violation_type": "Industrial",
            "priority": "High",
            "risk_score": 82,
            "recommended_action": "Factory inspection for hazardous emissions",
            "inspector": "Bangalore KSPCB Team",
            "status": "Pending",
            "aqi_impact": 14,
        },
        {
            "location": "Hebbagodi Electronics Hub",
            "location_lat": 12.8456,
            "location_lng": 77.6789,
            "violation_type": "Industrial",
            "priority": "Medium",
            "risk_score": 71,
            "recommended_action": "Compliance audit for waste management",
            "inspector": "Green Team",
            "status": "Active",
            "aqi_impact": 10,
        },
    ],
    "hyderabad": [
        {
            "location": "Kukatpally Pharma Hub",
            "location_lat": 17.4912,
            "location_lng": 78.4342,
            "violation_type": "Industrial",
            "priority": "High",
            "risk_score": 87,
            "recommended_action": "Pharmaceutical emission control notice",
            "inspector": "HPCB Enforcement",
            "status": "Active",
            "aqi_impact": 18,
        },
        {
            "location": "Balanagar Industrial Area",
            "location_lat": 17.4501,
            "location_lng": 78.4234,
            "violation_type": "Industrial",
            "priority": "Medium",
            "risk_score": 76,
            "recommended_action": "Conduct stack emission testing",
            "inspector": "Enforcement Team",
            "status": "Pending",
            "aqi_impact": 11,
        },
    ],
}

# ──────────────────────────────────────────────────────────────────────────────
# CITIZEN ADVISORIES
# ──────────────────────────────────────────────────────────────────────────────

MOCK_CITIZEN_ADVISORIES = {
    "delhi": [
        {
            "aqi_level": "Very Poor",
            "headline": "Air quality expected to worsen overnight",
            "risk_level": "High",
            "recommendations": [
                "Stay indoors as much as possible.",
                "Do not open windows or doors unnecessarily.",
                "Wear N95 mask even indoors if no air purifier.",
                "Avoid cooking on open flame.",
                "Postpone all non-essential travel.",
            ],
        },
        {
            "aqi_level": "Poor",
            "headline": "Avoid outdoor activity during morning peak hours",
            "risk_level": "Moderate",
            "recommendations": [
                "Reduce prolonged outdoor activity.",
                "Wear an N95 mask outdoors during peak hours.",
                "Keep windows closed between 8–10 AM and 6–9 PM.",
                "Use air purifiers indoors.",
            ],
        },
    ],
    "mumbai": [
        {
            "aqi_level": "Satisfactory",
            "headline": "Air quality is satisfactory",
            "risk_level": "Low",
            "recommendations": [
                "Sensitive groups should limit prolonged outdoor exertion.",
                "Keep windows open during cooler hours (early morning).",
                "N95 mask optional for those with respiratory conditions.",
            ],
        },
    ],
    "bangalore": [
        {
            "aqi_level": "Good",
            "headline": "Air quality is good",
            "risk_level": "Very Low",
            "recommendations": [
                "Outdoor activities are safe for all groups.",
                "Windows can be kept open freely.",
                "No special precautions needed.",
            ],
        },
    ],
    "hyderabad": [
        {
            "aqi_level": "Satisfactory",
            "headline": "Air quality is satisfactory",
            "risk_level": "Low",
            "recommendations": [
                "Sensitive groups should limit prolonged outdoor exertion.",
                "Keep windows open during cooler hours.",
                "Check AQI regularly for updates.",
            ],
        },
    ],
}

# ──────────────────────────────────────────────────────────────────────────────
# UTILITY FUNCTIONS
# ──────────────────────────────────────────────────────────────────────────────


def get_mock_cities():
    """Return list of all mock cities."""
    return MOCK_CITIES


def get_aqi_readings(city_id: str):
    """Get AQI readings for a specific city."""
    return MOCK_AQI_READINGS.get(city_id, [])


def get_pollution_sources(city_id: str):
    """Get pollution source attribution for a city."""
    return MOCK_POLLUTION_SOURCES.get(city_id, [])


def get_enforcement_violations(city_id: str):
    """Get enforcement violations for a city."""
    return MOCK_ENFORCEMENT_VIOLATIONS.get(city_id, [])


def get_citizen_advisories(city_id: str):
    """Get citizen advisories for a city."""
    return MOCK_CITIZEN_ADVISORIES.get(city_id, [])


def generate_forecast_series(base_aqi: float, hours: int = 48) -> list:
    """Generate forecast series for AQI."""
    import math

    forecast = []
    for i in range(hours):
        hour_of_day = i % 24
        diurnal_factor = (
            [
                0.85,
                0.80,
                0.78,
                0.76,
                0.80,
                0.95,
                1.15,
                1.30,
                1.25,
                1.10,
                1.00,
                0.95,
                0.90,
                0.88,
                0.90,
                0.95,
                1.05,
                1.20,
                1.35,
                1.30,
                1.15,
                1.05,
                0.95,
                0.90,
            ][hour_of_day]
        )
        trend = math.sin(i / 12) * 15
        noise = random.uniform(-12, 12)

        aqi_val = base_aqi * diurnal_factor + trend + noise
        aqi_val = max(15, round(aqi_val))

        forecast.append(
            {
                "hour": f"{hour_of_day:02d}:00",
                "aqi": aqi_val,
                "pm25": round(aqi_val * 0.39, 1),
                "pm10": round(aqi_val * 0.63, 1),
            }
        )
    return forecast
