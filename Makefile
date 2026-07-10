install:
	python -m pip install -e ".[dev]"

test:
	pytest -q

lint:
	ruff check .

baseline:
	python -m src.research.run_baseline
