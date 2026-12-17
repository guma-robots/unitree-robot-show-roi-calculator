"""Deterministic show fleet ROI calculator comparing new vs 48-pt inspected pre-owned units."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any, Dict, Optional

from .models import FLEET_MODELS, REGION_BASELINES


@dataclass
class ShowRoiResult:
    model_slug: str
    model_name: str
    region: str
    currency: str
    units: int
    show_fee_total: float
    operating_cost_per_show: float
    net_profit_per_show: float
    capex_new: float
    capex_used: float
    capex_savings: float
    payback_shows_new: Optional[int]
    payback_shows_used: Optional[int]
    payback_acceleration_shows: Optional[int]
    events_per_year: int
    annual_net_profit: float
    annual_roi_new_pct: float
    annual_roi_used_pct: float
    choreography_rehearsal_hours: float
    status: str  # PROFITABLE | UNPROFITABLE

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def calculate_show_roi(
    model_slug: str,
    region: str = "CN",
    units: int = 1,
    show_fee_total: Optional[float] = None,
    crew_logistics_cost: Optional[float] = None,
    events_per_year: int = 24,
    maintenance_pct_per_year: float = 0.06,
) -> ShowRoiResult:
    """Compute per-show margin, payback show count, and annual ROI for new vs used fleet CAPEX."""
    mslug = model_slug.strip().lower().replace("_", "-")
    if mslug not in FLEET_MODELS:
        raise ValueError(f"Unknown fleet model '{model_slug}'. Valid: {', '.join(sorted(FLEET_MODELS))}")
    rcode = region.strip().upper()
    if rcode not in REGION_BASELINES:
        raise ValueError(f"Unknown region '{region}'. Valid: {', '.join(sorted(REGION_BASELINES))}")
    if units <= 0:
        raise ValueError(f"units must be positive, got {units}")
    if events_per_year <= 0:
        raise ValueError(f"events_per_year must be positive, got {events_per_year}")

    m = FLEET_MODELS[mslug]
    reg = REGION_BASELINES[rcode]

    capex_new = round(m.new_msrp_cny * reg.fx_per_cny * units, 2)
    capex_used = round(m.used_grade_a_cny * reg.fx_per_cny * units, 2)
    capex_savings = round(capex_new - capex_used, 2)

    fee = round(reg.default_show_fee_per_unit * units, 2) if show_fee_total is None else round(float(show_fee_total), 2)
    if fee <= 0:
        raise ValueError(f"show_fee_total must be positive, got {fee}")

    ops_base = reg.default_crew_logistics_per_show if crew_logistics_cost is None else float(crew_logistics_cost)
    if ops_base < 0:
        raise ValueError(f"crew_logistics_cost cannot be negative, got {ops_base}")

    # Amortize annual preventive maintenance per show over events_per_year
    maint_per_show = (capex_used * maintenance_pct_per_year) / events_per_year
    op_cost = round(ops_base + maint_per_show, 2)
    net_show = round(fee - op_cost, 2)
    annual_net = round(net_show * events_per_year, 2)

    if net_show > 0:
        pb_new = math.ceil(capex_new / net_show)
        pb_used = math.ceil(capex_used / net_show)
        accel = pb_new - pb_used
        roi_new = round((annual_net / capex_new) * 100.0, 1)
        roi_used = round((annual_net / capex_used) * 100.0, 1)
        status = "PROFITABLE"
    else:
        pb_new = None
        pb_used = None
        accel = None
        roi_new = round((annual_net / capex_new) * 100.0, 1)
        roi_used = round((annual_net / capex_used) * 100.0, 1)
        status = "UNPROFITABLE"

    return ShowRoiResult(
        model_slug=m.slug,
        model_name=m.name,
        region=reg.code,
        currency=reg.currency,
        units=units,
        show_fee_total=fee,
        operating_cost_per_show=op_cost,
        net_profit_per_show=net_show,
        capex_new=capex_new,
        capex_used=capex_used,
        capex_savings=capex_savings,
        payback_shows_new=pb_new,
        payback_shows_used=pb_used,
        payback_acceleration_shows=accel,
        events_per_year=events_per_year,
        annual_net_profit=annual_net,
        annual_roi_new_pct=roi_new,
        annual_roi_used_pct=roi_used,
        choreography_rehearsal_hours=round(m.rehearsal_hours_per_show * (1.0 + 0.15 * max(0, units - 1)), 1),
        status=status,
    )
