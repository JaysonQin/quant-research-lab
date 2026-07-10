from __future__ import annotations

from src.backtest.vectorized import run_backtest
from src.data.synthetic import generate_price_series
from src.features.technical import add_moving_averages
from src.metrics.performance import annualized_sharpe, max_drawdown
from src.strategies.trend import moving_average_signal


def main() -> None:
    prices = generate_price_series()
    features = add_moving_averages(prices)
    positions = moving_average_signal(features)
    results = run_backtest(features[["close"]], positions)

    sharpe = annualized_sharpe(results["strategy_return"])
    drawdown = max_drawdown(results["equity"])

    print(f"Annualized Sharpe: {sharpe:.2f}")
    print(f"Maximum drawdown: {drawdown:.2%}")
    print(f"Ending equity: {results['equity'].iloc[-1]:.3f}")
    print(f"Benchmark equity: {results['benchmark_equity'].iloc[-1]:.3f}")


if __name__ == "__main__":
    main()
