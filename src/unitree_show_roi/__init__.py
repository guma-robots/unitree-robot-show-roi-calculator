"""Unitree event & rental fleet ROI calculator comparing new vs verified pre-owned CAPEX."""

from .calculator import ShowRoiResult, calculate_show_roi
from .models import FLEET_MODELS, REGION_BASELINES

__all__ = [
    "FLEET_MODELS",
    "REGION_BASELINES",
    "ShowRoiResult",
    "calculate_show_roi",
]
__version__ = "1.0.0"
