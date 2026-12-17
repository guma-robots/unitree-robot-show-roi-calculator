"""Hardware CAPEX and regional event baselines for Unitree commercial show fleets."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class FleetModelBaseline:
    slug: str
    name: str
    new_msrp_cny: float
    used_grade_a_cny: float
    rehearsal_hours_per_show: float


@dataclass(frozen=True)
class RegionBaseline:
    code: str
    name: str
    currency: str
    fx_per_cny: float
    default_show_fee_per_unit: float
    default_crew_logistics_per_show: float


FLEET_MODELS: Dict[str, FleetModelBaseline] = {
    "go2-edu": FleetModelBaseline("go2-edu", "Unitree Go2 EDU", 78000.0, 54000.0, 2.5),
    "r1": FleetModelBaseline("r1", "Unitree R1", 29900.0, 21528.0, 3.0),
    "g1-basic": FleetModelBaseline("g1-basic", "Unitree G1 (23-DoF Basic)", 85000.0, 62000.0, 4.0),
    "g1-edu": FleetModelBaseline("g1-edu", "Unitree G1 EDU", 249000.0, 172000.0, 4.0),
}

REGION_BASELINES: Dict[str, RegionBaseline] = {
    "CN": RegionBaseline("CN", "China Mainland", "CNY", 1.0, 6500.0, 1800.0),
    "US": RegionBaseline("US", "United States / North America", "USD", 0.14, 2400.0, 650.0),
    "EU": RegionBaseline("EU", "Europe (EU / EEA)", "EUR", 0.13, 2100.0, 580.0),
    "AE": RegionBaseline("AE", "UAE / Middle East", "USD", 0.14, 2800.0, 700.0),
}
