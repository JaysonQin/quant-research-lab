from __future__ import annotations

import pandas as pd


def moving_average_signal(features: pd.DataFrame) -> pd.Series:
    """Return next-period positions to avoid same-bar look-ahead bias."""
    raw_signal = (features["fast_ma"] > features["slow_ma"]).astype(float)
    return raw_signal.shift(1).fillna(0.0)
