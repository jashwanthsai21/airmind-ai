from sqlalchemy import (
    Column, Integer, Float, String, DateTime, Boolean,
    Text, ForeignKey, JSON
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class City(Base):
    __tablename__ = "cities"

    id         = Column(String, primary_key=True, index=True)  # e.g. 'delhi'
    name       = Column(String, nullable=False)
    lat        = Column(Float, nullable=False)
    lng        = Column(Float, nullable=False)
    population = Column(Integer, default=0)
    timezone   = Column(String, default="Asia/Kolkata")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    aqi_readings             = relationship("AQIReading",               back_populates="city", cascade="all, delete-orphan")
    pollution_sources        = relationship("PollutionSource",           back_populates="city", cascade="all, delete-orphan")
    enforcement_recs         = relationship("EnforcementRecommendation", back_populates="city", cascade="all, delete-orphan")
    advisories               = relationship("CitizenAdvisory",           back_populates="city", cascade="all, delete-orphan")
    simulation_scenarios     = relationship("SimulationScenario",        back_populates="city", cascade="all, delete-orphan")


class AQIReading(Base):
    __tablename__ = "aqi_readings"

    id            = Column(Integer, primary_key=True, index=True)
    city_id       = Column(String, ForeignKey("cities.id"), nullable=False, index=True)
    station_name  = Column(String, nullable=False)
    station_lat   = Column(Float, nullable=False)
    station_lng   = Column(Float, nullable=False)

    aqi           = Column(Float, nullable=False)
    pm25          = Column(Float)
    pm10          = Column(Float)
    no2           = Column(Float)
    so2           = Column(Float)
    co            = Column(Float)
    o3            = Column(Float)

    temperature   = Column(Float)
    humidity      = Column(Float)
    wind_speed    = Column(Float)
    wind_direction= Column(String)

    is_forecast   = Column(Boolean, default=False)
    forecast_hour = Column(Integer)           # hours ahead if forecast

    recorded_at   = Column(DateTime(timezone=True), nullable=False, index=True)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    city = relationship("City", back_populates="aqi_readings")


class PollutionSource(Base):
    __tablename__ = "pollution_sources"

    id          = Column(Integer, primary_key=True, index=True)
    city_id     = Column(String, ForeignKey("cities.id"), nullable=False, index=True)

    source_type = Column(String, nullable=False)   # Vehicular, Industrial, Construction, Biomass, Dust
    contribution_pct = Column(Float, nullable=False)
    aqi_impact  = Column(Float)
    color_hex   = Column(String, default="#6b7280")

    date        = Column(DateTime(timezone=True), nullable=False, index=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    city = relationship("City", back_populates="pollution_sources")


class EnforcementRecommendation(Base):
    __tablename__ = "enforcement_recommendations"

    id           = Column(Integer, primary_key=True, index=True)
    city_id      = Column(String, ForeignKey("cities.id"), nullable=False, index=True)

    location     = Column(String, nullable=False)
    location_lat = Column(Float)
    location_lng = Column(Float)

    violation_type = Column(String, nullable=False)  # Vehicular, Industrial, Construction, Biomass
    priority       = Column(String, default="Medium") # High, Medium, Low
    risk_score     = Column(Integer, nullable=False)   # 0-100

    recommended_action = Column(Text, nullable=False)
    inspector          = Column(String, default="Unassigned")

    status       = Column(String, default="Pending")  # Pending, Active, Resolved
    resolved_at  = Column(DateTime(timezone=True))

    aqi_impact   = Column(Float)                       # estimated AQI points contributed
    notes        = Column(Text)

    reported_at  = Column(DateTime(timezone=True), nullable=False)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())
    updated_at   = Column(DateTime(timezone=True), onupdate=func.now())

    city = relationship("City", back_populates="enforcement_recs")


class CitizenAdvisory(Base):
    __tablename__ = "citizen_advisories"

    id          = Column(Integer, primary_key=True, index=True)
    city_id     = Column(String, ForeignKey("cities.id"), nullable=False, index=True)

    aqi_level   = Column(String, nullable=False)   # Good, Satisfactory, Moderate, Poor, Very Poor, Severe
    language    = Column(String, default="en")     # en, hi, te, ...

    headline    = Column(String, nullable=False)
    recommendations = Column(JSON, nullable=False) # list of strings
    risk_level  = Column(String)                   # Very Low, Low, Moderate, High, Very High, Critical

    # Citizen pollution reports
    report_location    = Column(String)
    report_description = Column(Text)
    report_type        = Column(String)
    report_aqi         = Column(Float)
    report_submitted_at = Column(DateTime(timezone=True))

    is_report   = Column(Boolean, default=False)   # True if this row is a citizen report

    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    city = relationship("City", back_populates="advisories")


class SimulationScenario(Base):
    __tablename__ = "simulation_scenarios"

    id          = Column(Integer, primary_key=True, index=True)
    city_id     = Column(String, ForeignKey("cities.id"), nullable=False, index=True)

    name        = Column(String)                   # e.g. "Odd-Even Traffic"
    description = Column(Text)

    # Intervention parameters (0-100 %)
    traffic_reduction      = Column(Float, default=0.0)
    construction_reduction = Column(Float, default=0.0)
    industrial_reduction   = Column(Float, default=0.0)

    # Computed results
    base_aqi            = Column(Float)
    simulated_aqi       = Column(Float)
    aqi_reduction       = Column(Float)
    pct_reduction       = Column(Float)
    population_protected= Column(Integer)

    forecast_data       = Column(JSON)             # list of {hour, before, after}

    status      = Column(String, default="completed")  # pending, running, completed, failed
    run_by      = Column(String, default="system")

    created_at  = Column(DateTime(timezone=True), server_default=func.now())
    updated_at  = Column(DateTime(timezone=True), onupdate=func.now())

    city = relationship("City", back_populates="simulation_scenarios")
