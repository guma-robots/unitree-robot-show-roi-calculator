"""CLI entry point for unitree-robot-show-roi-calculator."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .calculator import ShowRoiResult, calculate_show_roi
from .models import FLEET_MODELS, REGION_BASELINES


def format_text(res: ShowRoiResult) -> str:
    cur = res.currency
    lines = [
        f"Unitree Show Fleet ROI [{res.status}]",
        f"  Fleet / Region    : {res.model_name} x{res.units} | {res.region} ({cur})",
        f"  CAPEX New vs Used : {cur} {res.capex_new:,.2f} vs {cur} {res.capex_used:,.2f} (save {cur} {res.capex_savings:,.2f})",
        f"  Show Fee / Ops    : {cur} {res.show_fee_total:,.2f} fee - {cur} {res.operating_cost_per_show:,.2f} ops = {cur} {res.net_profit_per_show:,.2f}/show",
        f"  Payback Shows     : {res.payback_shows_used} shows (Used) vs {res.payback_shows_new} shows (New) | -{res.payback_acceleration_shows} shows faster",
        f"  Annual ROI ({res.events_per_year:2d}x) : {res.annual_roi_used_pct:.1f}% (Used) vs {res.annual_roi_new_pct:.1f}% (New) | Net {cur} {res.annual_net_profit:,.2f}/yr",
        f"  50Hz Prep Hours   : {res.choreography_rehearsal_hours:.1f} h rehearsal estimate",
    ]
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="unitree-show-roi",
        description="Event & rental fleet ROI calculator comparing new vs verified pre-owned Unitree units.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List supported Unitree event models and regional baselines.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")

    p_est = sub.add_parser("estimate", help="Estimate show payback and new vs used fleet ROI.")
    p_est.add_argument("--model", required=True, help="go2-edu, r1, g1-basic, g1-edu")
    p_est.add_argument("--region", default="CN", help="CN, US, EU, AE")
    p_est.add_argument("--units", type=int, default=2)
    p_est.add_argument("--show-fee", type=float, default=None, help="Total fee per show in local currency.")
    p_est.add_argument("--crew-cost", type=float, default=None, help="Crew & transport cost per show.")
    p_est.add_argument("--events-year", type=int, default=24)
    p_est.add_argument("--format", choices=("text", "json"), default="text")

    args = parser.parse_args(argv)

    if args.cmd == "list":
        data = {
            "models": [vars(m) for m in FLEET_MODELS.values()],
            "regions": [vars(r) for r in REGION_BASELINES.values()],
        }
        if args.format == "json":
            print(json.dumps(data, indent=2))
        else:
            for m in FLEET_MODELS.values():
                print(f"{m.slug:10s} | {m.name:26s} | New CNY {m.new_msrp_cny:>8,.0f} | Used CNY {m.used_grade_a_cny:>8,.0f}")
            for r in REGION_BASELINES.values():
                print(f"{r.code:4s} | {r.name:28s} | {r.currency} default fee/unit={r.default_show_fee_per_unit:,.0f}")
        return 0

    try:
        res = calculate_show_roi(
            model_slug=args.model,
            region=args.region,
            units=args.units,
            show_fee_total=args.show_fee,
            crew_logistics_cost=args.crew_cost,
            events_per_year=args.events_year,
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(format_text(res))

    return 1 if res.status != "PROFITABLE" else 0


if __name__ == "__main__":
    sys.exit(main())
