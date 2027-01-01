# HedgeLab · Option Greeks

Compare five hedging policies on the same simulated paths. The experiment isolates the effect of rebalancing and adding gamma or vega hedges by measuring paired differences in replication error.

[Implementation](engine.py) · [Tests](tests/test_comparison.py) · [Specification](SPEC.md) · [Screenshot](docs/light.png) · [CI runs](https://github.com/MohitDesabathina/hedgelab-greeks/actions/workflows/ci.yml)

[Regression test](https://github.com/MohitDesabathina/hedgelab-greeks/blob/d46d8831adce8b5f22a5dfdade4002ffb532cc95/tests/test_comparison.py#L5) · After swapping the reference strategy, the test compares the new upper 95% confidence bound with the negative of the original lower bound.

> **Project history.** Published on GitHub in December 2026. The commit history includes reconstructed milestones. [Development notes](STATUS.md) explain the dates and the scope of the tests.

Select a reference policy to compare absolute net replication errors on identical paths. The CSV records settings and reference. Student t intervals use the paired differences across independent paths. They omit model risk and multiple comparison adjustments. Switching policies reuses the current session's simulation.

## Local installation

On Windows x64 run setup.bat online then run.bat. Open http://127.0.0.1:8816/ and stop with Ctrl+C. Run verify.bat fast or verify.bat full. For macOS use sh setup.sh online, sh run.sh and sh verify.sh full. Both macOS targets are unverified and depend on compatible wheels. Full checks require Chrome and Node 24.22.3 on PATH for the DevTools pipe. No Node package installation is needed.

For offline setup copy .tools/cache/runtime and .tools/cache/wheels from a verified installation on the same platform into matching paths in a fresh extraction and pass offline to setup. Setup verifies the archive before extraction, builds a virtual environment and installs from a hash-locked wheel cache. Run the PowerShell 7 release script from the project directory with -Online for clean source checks. It retains fresh installations, stage logs and hashes under .runtime.

Only save synthetic settings. Settings live in .runtime/scenario.db. Keep the loopback server private. Anyone with local access can modify settings. If a save conflicts, reload before retrying. Preserve a damaged settings file and use a fresh directory for recovery.

## Experiment

Choose model 1 (GBM), 2 (Heston) or 3 (compensated jumps). Compare mean, net SD and left tail after changing costs and interval. Download individual paths for attribution. One short 100-strike call, spot 100, 20% starting volatility, 63/252 years. Auxiliary ATM-at-inception calls live another .125 and .5 years. Charge proportional cost on stock and option premium turnover including close. The band clips the previous stock position to the delta interval. Other strategies target neutral exposures subject to eight units per hedge option. Guard events indicate clipping or singular solves.

Reference Greeks always use GBM. Gamma differentiates the one-day conditional call twice after simulating the previous 62 days. Likelihood scores use the terminal lognormal density. The Heston scheme floors simulated variance at zero and marking volatility at 5%. Model marks ignore stochastic and jump premia.
