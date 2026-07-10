from __future__ import annotations

import numpy as np
import pandas as pd


def generate_price_series(
    periods: int = 750,
    seed: int = 42,
    annual_drift: float = 0.08,
    annual_volatility: float = 0.22,
) -> pd.DataFrame:
    """Generate synthetic daily prices for pipeline validation only."""
    rng = np.random.default_rng(seed)
    daily_drift = annual_drift / 252
    daily_vol = annual_volatility / np.sqrt(252)
    returns = rng.normal(daily_drift, daily_vol, periods)
    prices = 100 * np.exp(np.cumsum(returns))
    dates = pd.bdate_range("2022-01-03", periods=periods)
    return pd.DataFrame({"close": prices}, index=dates)
