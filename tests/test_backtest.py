from src.backtest.vectorized import run_backtest
from src.data.synthetic import generate_price_series
from src.features.technical import add_moving_averages
from src.metrics.performance import annualized_sharpe, max_drawdown
from src.strategies.trend import moving_average_signal


def test_backtest_pipeline() -> None:
    prices = generate_price_series(periods=200)
    features = add_moving_averages(prices)
    positions = moving_average_signal(features)
    results = run_backtest(features[["close"]], positions)

    assert len(results) == 200
    assert results["equity"].notna().all()
    assert -1.0 <= max_drawdown(results["equity"]) <= 0.0
    assert isinstance(annualized_sharpe(results["strategy_return"]), float)
