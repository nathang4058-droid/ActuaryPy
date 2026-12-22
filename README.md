# ActuaryPy

ActuaryPy is an early-stage, open-source Python toolkit for exploring core actuarial methods: compound insurance losses, policy coverage, risk measures, loss reserving, and financial mathematics. It is intended for actuarial students, instructors, and analysts building transparent prototypes.

Version 0.1.0 • MIT license • Python 3.10+

## Installation

Clone or download the repository, open a terminal in its root, and install:

```bash
python -m pip install .
```

For development use `python -m pip install -e .`. To run the Jupyter examples, install `python -m pip install -e ".[examples]"`, then run `jupyter lab`.

This release is designed for installation from source; no PyPI publication is implied.

## Quick start: model insurance losses

```python
from actuarypy import (
    PoissonFrequency, GammaSeverity, aggregate_moments,
    simulate_aggregate, summarize_losses, pure_premium,
)

frequency = PoissonFrequency(rate=4)
severity = GammaSeverity(shape=2, scale=500)
mean, variance = aggregate_moments(frequency, severity)
print(mean, variance)  # 4000.0, 6000000.0

losses = simulate_aggregate(
    frequency, severity, trials=50_000, seed=42,
    deductible=250, limit=2000,
)
summary = summarize_losses(losses, confidence=0.95)
print(summary)
print(pure_premium(summary.mean, exposure=1))
```

The analytic moments refer to ground-up losses. The simulation applies a **per-claim** deductible and payment limit; its average is an estimated covered loss, not a charged insurance premium.

## Examples

- [Frequency/severity and coverage analysis](examples/01_loss_modeling.ipynb): simulate claims, compare analytic and empirical moments, chart loss distributions, and compare coverage designs.
- [Financial mathematics](examples/02_financial_math.ipynb): compare annuities and calculate a loan amortization schedule.
- [Paid loss reserving](examples/03_reserving.ipynb): calculate development factors, project a synthetic claims triangle, and explore tail-factor sensitivity.

All example data are synthetic and all simulations use explicit random seeds.

## Methods and API

| Area | Public functions and models | Interpretation |
| --- | --- | --- |
| Frequency | `PoissonFrequency(rate)`, `NegativeBinomialFrequency(r,p)` | Claims per period; negative binomial counts failures before r successes |
| Severity | `ExponentialSeverity(scale)`, `GammaSeverity(shape,scale)`, `LognormalSeverity(mu,sigma)` | Nonnegative claim size models; mu and sigma are log-scale parameters |
| Aggregate losses | `aggregate_moments(frequency,severity)`, `simulate_aggregate(...)` | Analytic ground-up moments and Monte Carlo aggregate losses |
| Coverage | `apply_layer(losses,deductible,limit)`, `pure_premium(expected_loss,exposure)` | Claim payment and expected loss per exposure |
| Risk | `value_at_risk(losses,confidence)`, `expected_shortfall(losses,confidence)`, `summarize_losses(...)` | Empirical quantile, worst-tail mean, and summary |
| Finance | `present_value`, `future_value`, `annuity_present_value`, `cashflow_present_value`, `loan_schedule` | Effective interest rates per period; cash flows start at time zero |
| Reserving | `chain_ladder(triangle,tail_factor=1)` | Deterministic cumulative paid-loss projections |

### Mathematical conventions

- Aggregate loss: S = X₁ + … + Xₙ. If N is independent of iid severities, E[S] = E[N]E[X] and Var(S) = E[N]Var(X) + Var(N)E[X]².
- Layer payment: min(max(X − deductible, 0), limit); a limit of None is unlimited.
- VaR: empirical inverse-CDF quantile at confidence c. Expected shortfall averages the worst 1−c proportion with fractional weighting at the quantile boundary.
- Annuity-immediate: payment × (1 − (1+i)⁻ⁿ)/i. At i=0 the factor is n; annuity-due multiplies by 1+i.
- Chain ladder: each age-to-age factor is the ratio of matched cumulative column totals. Project observed rows to the last age, apply an optional tail factor, then subtract latest paid losses.

## Testing

From the repository root:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

The repository includes CI configuration for Python 3.10–3.13 and tests for formulas, coverage boundaries, simulation reproducibility, empirical risk measures, reserving, and invalid inputs.

## Scope and limitations

This is educational/prototyping software, not a certified pricing, capital, reserving, or financial decision system. It assumes independent claim counts and iid severities, stationary input distributions, and per-claim (not aggregate) policy terms. Chain ladder uses a simple square cumulative paid triangle with nondecreasing observed losses and no stochastic reserve uncertainty. It does not handle claim recoveries, inflation, exposures changing by period, or parameter estimation. Simulation outputs are estimates; check sample size and input assumptions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and contribution guidelines. Useful improvements include additional severity models, parameter fitting, more realistic insurance terms, and stochastic reserving with validation.

## License

MIT — see [LICENSE](LICENSE).
