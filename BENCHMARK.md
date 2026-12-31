# Measurements

Run .venv/Scripts/python.exe scripts/measure.py with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. See docs/raw.json for all sample durations, Python, NumPy and hardware metadata. Linear percentiles exclude startup and browser rendering.

30 runs, seeds 0–29, 2,000 Heston paths each, five policies, 63 days, 3-day rebalancing. p50 89.82 ms, p95 116.53 ms, p99 153.75 ms. Excludes the independent reference estimator.

The measurement script overwrites the [committed sample](docs/raw.json). Run it in a separate working copy to preserve the original measurements for comparison.
