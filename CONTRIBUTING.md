# Contributing

ActuaryPy welcomes contributions that make actuarial methods more understandable, reproducible, and reliable.

1. Open an issue to discuss a bug or substantial change.
2. Fork the repository and create a branch for your work.
3. Install locally with `python -m pip install -e .`.
4. Add tests for new behavior; include assumptions, parameter conventions, and a reproducible example.
5. Run `python -m unittest discover -s tests -v`.
6. Submit a pull request describing the change and how it was validated.

Use descriptive names, NumPy vectorization where useful, and explicit random seeds in stochastic tests. Avoid adding personal information or confidential insurance data. Example data should be synthetic or openly licensed with attribution.

Please communicate respectfully and review actuarial formulas for boundary cases as well as typical inputs.

## Initial roadmap

- Add inverse-Gaussian and Pareto severity models with documented parameterizations.
- Fit frequency/severity distributions to synthetic data and compare goodness of fit.
- Support policy-level aggregate deductibles and limits.
- Explore stochastic reserving and reserve variability.
- Improve documentation through independently reproducible calculations.

These are planned ideas, not completed features.
