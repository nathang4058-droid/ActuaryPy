"""Empirical upper-tail measures for simulated nonnegative losses."""
from dataclasses import dataclass
import math
import numpy as np
from ._validation import probability

def _losses(losses):
    values = np.asarray(losses, dtype=float)
    if values.ndim != 1 or not values.size or np.any(~np.isfinite(values)) or np.any(values < 0):
        raise ValueError("losses must be a nonempty 1-D array of finite nonnegative values")
    return values

def value_at_risk(losses, confidence=0.95):
    """Empirical inverse-CDF quantile: smallest loss with CDF >= confidence."""
    x = np.sort(_losses(losses))
    c = probability(confidence, "confidence")
    return float(x[math.ceil(c*len(x))-1])

def expected_shortfall(losses, confidence=0.95):
    """Mean of the worst (1-confidence) fraction of empirical probability.

    Fractional boundary weight ensures correct results even with ties or
    confidence levels not aligned with the sample size.
    """
    x = np.sort(_losses(losses))[::-1]
    c = probability(confidence, "confidence")
    tail = (1-c)*len(x)
    whole = int(tail)
    fraction = tail - whole
    total = float(x[:whole].sum())
    if fraction and whole < len(x):
        total += fraction*float(x[whole])
    return total/tail

@dataclass(frozen=True)
class LossSummary:
    mean: float
    standard_deviation: float
    var: float
    expected_shortfall: float
    confidence: float
    trials: int

def summarize_losses(losses, confidence=0.95):
    """Summarize loss simulations using population SD (ddof=0)."""
    x = _losses(losses)
    return LossSummary(float(x.mean()), float(x.std()), value_at_risk(x, confidence),
                       expected_shortfall(x, confidence), confidence, len(x))
