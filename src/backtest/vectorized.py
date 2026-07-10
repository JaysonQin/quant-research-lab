from __future__ import annotations

import pandas as pd


def run_backtest(
    prices: pd.DataFrame,
    positions: pd.Series,
    cost_bps: float = 5.0,
) -> pd.DataFrame:
    result = prices.copy()
    result["asset_return"] = result["close"].pct_change().fillna(0.0)
    result["position"] = positions.reindex(result.index).fillna(0.0)
    result["turnover"] = result["position"].diff().abs().fillna(result["position"].abs())
    result["cost"] = result["turnover"] * cost_bps / 10_000
    result["strategy_return"] = result["position"] * result["asset_return"] - result["cost"]
    result["equity"] = (1 + result["strategy_return"]).cumprod()
    result["benchmark_equity"] = (1 + result["asset_return"]).cumprod()
    return result
