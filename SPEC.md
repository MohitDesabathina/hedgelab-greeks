# HedgeLab Greeks

Local Streamlit + NumPy research lab. Quantify discrete replication error of one short ATM European call with zero rates. Simulate 63 business days of GBM, correlated Heston full-truncation-style Euler and compensated lognormal jumps. Synthetic data only. No trading or market connections.

## Acceptance

* Compare analytic, pathwise and likelihood-ratio GBM delta and vega with simulation standard errors. Compare LR gamma with analytic curvature and pathwise differentiation of a one-step conditional price to avoid differentiating the payoff kink. Check independent finite differences and statistical agreement.
* Compare delta, delta with stock trading bands, delta-gamma, delta-vega and combined neutralization using longer-lived calls. Use bounded ratios, flag clipping and unstable matrices. Test initial exposures, the zero-cost limit and seeded reproducibility. Use the small-cost [Whalley–Wilmott half-width convention](https://raw.githubusercontent.com/pfnet-research/pfhedge/main/pfhedge/nn/functional.py) with risk aversion one. Compare terminal standard deviation, mean and fifth percentile. Show signed attribution of liability, stock, hedge options and costs including final liquidation. Verify the identity per path. Rebalance on a user-selected schedule.
* Run locally with revisioned SQLite for numeric settings only, browser save and restart, responsive light and dark views, interruption and lock tests. Reject unsafe stores. Provide summary and attribution downloads. Benchmark populated scenarios with raw samples and percentiles. Check dependency metadata and isolate clean online and cached installs. Fast suite under 60 seconds. Export deterministic source ZIP, Windows runtime checks and shell syntax on Windows.

## Design self-review

Calls of the same maturity have collinear gamma and vega under a flat volatility. Use two distinct residual maturities. Treat instantaneous volatility as a marking proxy, with explicit limitations on stochastic and jump paths. A band applied only to the delta strategy avoids implying joint multi-asset optimality.
