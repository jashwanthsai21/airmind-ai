"""
AIRMIND AI - API Routers
Router modules for FastAPI endpoints.
"""

from . import cities
from . import aqi
from . import attribution
from . import enforcement
from . import citizen
from . import simulator

__all__ = [
    "cities",
    "aqi",
    "attribution",
    "enforcement",
    "citizen",
    "simulator",
]
