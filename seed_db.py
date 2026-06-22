"""
Database seeding script for AIRMIND AI.
Populates SQLite database with mock data for demonstration and testing.

Usage:
    python backend/app/data/seed_db.py
"""

import os
import sys
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from app.database import SessionLocal, engine, Base
from app import models
from app.data.mock_datasets import (
    get_mock_cities,
    get_aqi_readings,
    get_pollution_sources,
    get_enforcement_violations,
    get_citizen_advisories,
)


def seed_cities(db):
    """Seed cities into the database."""
    print("🌍 Seeding cities...")
    cities = get_mock_cities()

    for city_data in cities:
        existing = db.query(models.City).filter(models.City.id == city_data["id"]).first()
        if existing:
            print(f"  ✓ City '{city_data['name']}' already exists, skipping.")
            continue

        city = models.City(**city_data)
        db.add(city)
        print(f"  ✓ Added city: {city_data['name']}")

    db.commit()
    print("✅ Cities seeded successfully.\n")


def seed_aqi_readings(db):
    """Seed AQI readings for all cities."""
    print("📊 Seeding AQI readings...")
    cities = get_mock_cities()
    now = datetime.utcnow()

    for city in cities:
        city_id = city["id"]
        readings = get_aqi_readings(city_id)

        for reading_data in readings:
            # Check if reading already exists
            existing = (
                db.query(models.AQIReading)
                .filter(
                    models.AQIReading.city_id == city_id,
                    models.AQIReading.station_name == reading_data["station_name"],
                )
                .first()
            )
            if existing:
                continue

            reading = models.AQIReading(
                city_id=city_id,
                station_name=reading_data["station_name"],
                station_lat=reading_data["station_lat"],
                station_lng=reading_data["station_lng"],
                aqi=reading_data["aqi"],
                pm25=reading_data["pm25"],
                pm10=reading_data["pm10"],
                no2=reading_data.get("no2"),
                so2=reading_data.get("so2"),
                co=reading_data.get("co"),
                o3=reading_data.get("o3"),
                temperature=reading_data.get("temperature"),
                humidity=reading_data.get("humidity"),
                wind_speed=reading_data.get("wind_speed"),
                wind_direction=reading_data.get("wind_direction"),
                is_forecast=False,
                recorded_at=now,
            )
            db.add(reading)
            print(f"  ✓ Added reading: {reading_data['station_name']} ({city_id})")

    db.commit()
    print("✅ AQI readings seeded successfully.\n")


def seed_pollution_sources(db):
    """Seed pollution source attribution data."""
    print("🏭 Seeding pollution sources...")
    cities = get_mock_cities()
    now = datetime.utcnow()

    for city in cities:
        city_id = city["id"]
        sources = get_pollution_sources(city_id)

        for source_data in sources:
            # Check if source already exists for today
            existing = (
                db.query(models.PollutionSource)
                .filter(
                    models.PollutionSource.city_id == city_id,
                    models.PollutionSource.source_type == source_data["source_type"],
                )
                .first()
            )
            if existing:
                continue

            source = models.PollutionSource(
                city_id=city_id,
                source_type=source_data["source_type"],
                contribution_pct=source_data["contribution_pct"],
                aqi_impact=round(source_data["contribution_pct"] * 1.8, 1),
                color_hex=source_data["color_hex"],
                date=now,
            )
            db.add(source)
            print(f"  ✓ Added source: {source_data['source_type']} ({city_id})")

    db.commit()
    print("✅ Pollution sources seeded successfully.\n")


def seed_enforcement_violations(db):
    """Seed enforcement violations."""
    print("⚖️  Seeding enforcement violations...")
    cities = get_mock_cities()
    now = datetime.utcnow()

    for city in cities:
        city_id = city["id"]
        violations = get_enforcement_violations(city_id)

        for i, violation_data in enumerate(violations):
            # Check if violation already exists
            existing = (
                db.query(models.EnforcementRecommendation)
                .filter(
                    models.EnforcementRecommendation.city_id == city_id,
                    models.EnforcementRecommendation.location
                    == violation_data["location"],
                )
                .first()
            )
            if existing:
                continue

            violation = models.EnforcementRecommendation(
                city_id=city_id,
                location=violation_data["location"],
                location_lat=violation_data["location_lat"],
                location_lng=violation_data["location_lng"],
                violation_type=violation_data["violation_type"],
                priority=violation_data["priority"],
                risk_score=violation_data["risk_score"],
                recommended_action=violation_data["recommended_action"],
                inspector=violation_data["inspector"],
                status=violation_data["status"],
                aqi_impact=violation_data.get("aqi_impact"),
                reported_at=now - timedelta(hours=i + 1),
            )
            db.add(violation)
            print(f"  ✓ Added violation: {violation_data['location']} ({city_id})")

    db.commit()
    print("✅ Enforcement violations seeded successfully.\n")


def seed_citizen_advisories(db):
    """Seed citizen advisories."""
    print("📢 Seeding citizen advisories...")
    cities = get_mock_cities()
    now = datetime.utcnow()

    for city in cities:
        city_id = city["id"]
        advisories = get_citizen_advisories(city_id)

        for advisory_data in advisories:
            # Check if advisory already exists
            existing = (
                db.query(models.CitizenAdvisory)
                .filter(
                    models.CitizenAdvisory.city_id == city_id,
                    models.CitizenAdvisory.aqi_level == advisory_data["aqi_level"],
                    models.CitizenAdvisory.is_report == False,
                )
                .first()
            )
            if existing:
                continue

            advisory = models.CitizenAdvisory(
                city_id=city_id,
                aqi_level=advisory_data["aqi_level"],
                language="en",
                headline=advisory_data["headline"],
                recommendations=advisory_data["recommendations"],
                risk_level=advisory_data.get("risk_level"),
                is_report=False,
            )
            db.add(advisory)
            print(f"  ✓ Added advisory: {advisory_data['headline']} ({city_id})")

    db.commit()
    print("✅ Citizen advisories seeded successfully.\n")


def main():
    """Run all seeding functions."""
    print("\n" + "=" * 60)
    print("  AIRMIND AI - Database Seeding Script")
    print("=" * 60 + "\n")

    # Create all tables
    print("🔧 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created.\n")

    # Initialize session
    db = SessionLocal()

    try:
        # Seed all data
        seed_cities(db)
        seed_aqi_readings(db)
        seed_pollution_sources(db)
        seed_enforcement_violations(db)
        seed_citizen_advisories(db)

        print("=" * 60)
        print("  ✨ Database seeding completed successfully!")
        print("=" * 60 + "\n")

    except Exception as e:
        db.rollback()
        print(f"\n❌ Error during seeding: {str(e)}\n")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
