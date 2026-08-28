from __future__ import annotations

import pandas as pd

from .carry_roll import carry_roll_metrics


def build_portfolio_carry_report(contracts: pd.DataFrame, market: pd.DataFrame) -> pd.DataFrame:
    metrics = carry_roll_metrics(contracts, market)
    summary = metrics.copy()
    summary["relative_value_rank"] = summary["carry_bps"].rank(ascending=False, method="dense")
    return summary
