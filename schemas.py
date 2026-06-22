from pydantic import BaseModel, Field, validator
from typing import Optional, List, Any
from datetime import datetime


# ── City ──────────────────────────────────────────────────────────────────────

class CityBase(BaseModel):
    id:         str
    name:       str
    lat:        float
    lng:        float
    population: Optional[int] = 0
    timezone:   Optional[str] = "Asia/Kolkata"


class CityCreate(CityBase):
    pass


class CityResponse(CityBase):
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CityOverviewResponse(BaseModel):
    city:       CityResponse
    current_aqi: Optional[float] = None
    aqi_label:  Optional[str]   = None
    stations_online: int = 0
    active_violations: int = 0
    population_at_risk: int = 0


# ── AQI Reading ───────────────────────────────────────────────────────────────

class AQIReadingBase(BaseModel):
    city_id:        str
    station_name:   str
    station_lat:    float
    station_lng:    float
    aqi:            float
    pm25:           Optional[float] = None
    pm10:           Optional[float] = None
    no2:            Optional[float] = None
    so2:            Optional[float] = None
    co:             Optional[float] = None
    o3:             Optional[float] = None
    temperature:    Optional[float] = None
    humidity:       Optional[float] = None
    wind_speed:     Optional[float] = None
    wind_direction: Optional[str]   = None
    is_forecast:    Optional[bool]  = False
    forecast_hour:  Optional[int]   = None
    recorded_at:    datetime


class AQIReadingCreate(AQIReadingBase):
    pass


class AQIReadingResponse(AQIReadingBase):
    id:         int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AQICurrentResponse(BaseModel):
    aqi:            float
    pm25:           Optional[float] = None
    pm10:           Optional[float] = None
    no2:            Optional[float] = None
    so2:            Optional[float] = None
    co:             Optional[float] = None
    o3:             Optional[float] = None
    temperature:    Optional[float] = None
    humidity:       Optional[float] = None
    wind_speed:     Optional[float] = None
    wind_direction: Optional[str]   = None
    updated_at:     datetime


class AQIForecastPoint(BaseModel):
    hour:   str
    aqi:    float
    pm25:   Optional[float] = None


class AQIHeatmapCell(BaseModel):
    id:     str
    bounds: List[List[float]]   # [[south, west], [north, east]]
    aqi:    float


class AQIStationResponse(BaseModel):
    id:           int
    name:         str
    lat:          float
    lng:          float
    aqi:          float
    pm25:         Optional[float] = None
    pm10:         Optional[float] = None
    status:       str = "Online"
    recorded_at:  datetime


# ── Pollution Source / Attribution ────────────────────────────────────────────

class PollutionSourceBase(BaseModel):
    city_id:           str
    source_type:       str
    contribution_pct:  float
    aqi_impact:        Optional[float] = None
    color_hex:         Optional[str]   = "#6b7280"
    date:              datetime


class PollutionSourceCreate(PollutionSourceBase):
    pass


class PollutionSourceResponse(PollutionSourceBase):
    id:         int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AttributionBreakdownResponse(BaseModel):
    date:    str
    sources: List[PollutionSourceResponse]


class WindTrajectoryResponse(BaseModel):
    city_id:    str
    points:     List[dict]      # [{lat, lng, intensity}]
    direction:  str
    speed:      float


# ── Enforcement ───────────────────────────────────────────────────────────────

class EnforcementBase(BaseModel):
    city_id:            str
    location:           str
    location_lat:       Optional[float] = None
    location_lng:       Optional[float] = None
    violation_type:     str
    priority:           Optional[str]   = "Medium"
    risk_score:         int = Field(..., ge=0, le=100)
    recommended_action: str
    inspector:          Optional[str]   = "Unassigned"
    status:             Optional[str]   = "Pending"
    aqi_impact:         Optional[float] = None
    notes:              Optional[str]   = None
    reported_at:        datetime


class EnforcementCreate(EnforcementBase):
    pass


class EnforcementUpdate(BaseModel):
    status:    Optional[str] = None
    inspector: Optional[str] = None
    notes:     Optional[str] = None
    priority:  Optional[str] = None


class EnforcementResponse(EnforcementBase):
    id:          int
    resolved_at: Optional[datetime] = None
    created_at:  Optional[datetime] = None
    updated_at:  Optional[datetime] = None

    class Config:
        from_attributes = True


class EnforcementStatsResponse(BaseModel):
    total:    int
    pending:  int
    active:   int
    resolved: int
    high_priority: int


class EnforcementHotspotResponse(BaseModel):
    location:     str
    lat:          Optional[float] = None
    lng:          Optional[float] = None
    risk_score:   int
    violation_type: str
    count:        int


# ── Citizen ───────────────────────────────────────────────────────────────────

class CitizenAdvisoryResponse(BaseModel):
    city_id:        str
    aqi_level:      str
    language:       str
    headline:       str
    recommendations: List[str]
    risk_level:     Optional[str] = None
    aqi:            Optional[float] = None


class CitizenReportCreate(BaseModel):
    city:        str
    location:    str
    description: str
    type:        str
    aqi:         Optional[float] = None


class CitizenReportResponse(BaseModel):
    id:          int
    city_id:     str
    location:    str
    description: str
    report_type: str
    aqi:         Optional[float] = None
    submitted_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CitizenAlertResponse(BaseModel):
    id:          int
    city_id:     str
    aqi_level:   str
    headline:    str
    severity:    str
    created_at:  Optional[datetime] = None


# ── Simulator ─────────────────────────────────────────────────────────────────

class SimulationRequest(BaseModel):
    city:                   str
    traffic_reduction:      float = Field(default=0.0, ge=0, le=100)
    construction_reduction: float = Field(default=0.0, ge=0, le=100)
    industrial_reduction:   float = Field(default=0.0, ge=0, le=100)
    name:                   Optional[str] = None


class SimulationResponse(BaseModel):
    id:                  int
    city_id:             str
    name:                Optional[str] = None
    traffic_reduction:   float
    construction_reduction: float
    industrial_reduction: float
    base_aqi:            Optional[float] = None
    simulated_aqi:       Optional[float] = None
    aqi_reduction:       Optional[float] = None
    pct_reduction:       Optional[float] = None
    population_protected: Optional[int]  = None
    forecast_data:       Optional[List[Any]] = None
    status:              str
    created_at:          Optional[datetime] = None

    class Config:
        from_attributes = True


class SimulationScenarioTemplate(BaseModel):
    id:                     str
    label:                  str
    traffic_reduction:      float
    construction_reduction: float
    industrial_reduction:   float
    description:            Optional[str] = None


# ── Generic ───────────────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status:  str = "ok"
    version: str = "1.0.0"
    db:      str = "connected"


class ErrorResponse(BaseModel):
    detail: str
