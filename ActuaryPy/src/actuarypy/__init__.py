"""Transparent actuarial calculations and reproducible insurance models."""
from .finance import (
    present_value, future_value, annuity_present_value, cashflow_present_value,
    loan_schedule, LoanPayment,
)
from .loss import (
    PoissonFrequency, NegativeBinomialFrequency, ExponentialSeverity,
    GammaSeverity, LognormalSeverity, aggregate_moments, apply_layer,
    simulate_aggregate, pure_premium,
)
from .risk import value_at_risk, expected_shortfall, summarize_losses, LossSummary
from .reserving import chain_ladder, ChainLadderResult

__version__ = "0.1.0"
__all__ = [
    "present_value", "future_value", "annuity_present_value",
    "cashflow_present_value", "loan_schedule", "LoanPayment",
    "PoissonFrequency", "NegativeBinomialFrequency", "ExponentialSeverity",
    "GammaSeverity", "LognormalSeverity", "aggregate_moments", "apply_layer",
    "simulate_aggregate", "pure_premium", "value_at_risk",
    "expected_shortfall", "summarize_losses", "LossSummary",
    "chain_ladder", "ChainLadderResult",
]
