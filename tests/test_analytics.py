import pandas as pd

from futures_forwards_carry_roll.analytics import build_portfolio_carry_report


def test_build_portfolio_carry_report() -> None:
    contracts = pd.DataFrame([
        {"contract": "TUH6", "instrument": "2Y Treasury Future", "price": 101.25, "spot_price": 100.95, "forward_price": 101.40, "days_to_roll": 28, "contract_size": 200000},
        {"contract": "FVH6", "instrument": "5Y Treasury Future", "price": 109.75, "spot_price": 109.20, "forward_price": 109.90, "days_to_roll": 28, "contract_size": 100000},
    ])
    market = pd.DataFrame([
        {"curve_name": "treasury", "front_month": "TUH6", "next_month": "TUM6", "spot_rate": 0.031, "forward_rate": 0.032},
    ])
    report = build_portfolio_carry_report(contracts, market)
    assert len(report) == 2
    assert {"carry_bps", "roll_bps", "relative_value_rank"}.issubset(report.columns)
