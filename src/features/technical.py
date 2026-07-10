from __future__ import annotations

import pandas as pd


def add_moving_averages(
    prices: pd.DataFrame,
    fast_window: int = 20,
    slow_window: int = 60,
) -> pd.DataFrame:
    result = prices.copy()
    result["fast_ma"] = result["close"].rolling(fast_window).mean()
    result["slow_ma"] = result["close"].rolling(slow_window).mean()
    return result
