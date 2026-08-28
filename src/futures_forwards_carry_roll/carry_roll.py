from __future__ import annotations

import pandas as pd


def carry_roll_metrics(contracts: pd.DataFrame, market: pd.DataFrame) -> pd.DataFrame:
    required_contracts = {"contract", "instrument", "price", "spot_price", "forward_price", "days_to_roll", "contract_size"}
    required_market = {"curve_name", "front_month", "next_month", "spot_rate", "forward_rate"}
    if required_contracts - set(contracts.columns):
        raise ValueError("contracts file missing required columns")
    if required_market - set(market.columns):
        raise ValueError("market file missing required columns")

    front_curve = market.iloc[0]
    frame = contracts.copy()
    frame["basis"] = frame["price"] - frame["spot_price"]
    frame["forward_basis"] = frame["forward_price"] - frame["price"]
    frame["carry_bps"] = ((frame["forward_price"] - frame["price"]) / frame["price"]) * 10000
    frame["roll_bps"] = ((frame["price"] - frame["spot_price"]) / frame["spot_price"]) * 10000
    frame["curve_context_spot_rate"] = float(front_curve["spot_rate"])
    frame["curve_context_forward_rate"] = float(front_curve["forward_rate"])
    frame["hedge_signal"] = frame["carry_bps"].apply(lambda x: "Favorable" if x > 0 else "Unfavorable")
    cols = ["contract", "instrument", "basis", "forward_basis", "carry_bps", "roll_bps", "hedge_signal"]
    return frame[cols].sort_values("carry_bps", ascending=False)
