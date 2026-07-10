# Quant Research Lab

A reproducible research platform for testing market hypotheses, evaluating strategies, and documenting results with realistic assumptions.

## Portfolio goals

This project is designed to demonstrate:

- Market-data engineering
- Statistical research
- Signal construction
- Time-series validation
- Backtesting without look-ahead bias
- Transaction-cost modeling
- Portfolio construction
- Risk analysis
- Reproducible research reports
- Software engineering and testing

## Initial architecture

```text
market data -> cleaning -> features -> signals -> portfolio -> costs -> performance report
```

## Research standards

Every strategy must include:

1. A written hypothesis
2. A clearly defined information set
3. Train/validation/test separation
4. Transaction costs and slippage
5. Benchmark comparison
6. Sensitivity analysis
7. Failure analysis
8. Reproducible code

## Milestones

1. Repository setup and vectorized baseline backtest
2. Real market-data pipeline
3. Trend and mean-reversion hypotheses
4. Walk-forward validation
5. Cost and slippage models
6. Portfolio and risk layer
7. ML-based alpha research
8. Final research paper and dashboard

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
python -m src.research.run_baseline
```

## Current baseline

The starter strategy runs on synthetic price data only to validate the research pipeline. Real data will be added in the next milestone.
