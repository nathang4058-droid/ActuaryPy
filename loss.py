"""Independent frequency/severity models for nonnegative insurance losses."""
from dataclasses import dataclass
import math
from typing import Protocol
import numpy as np
from ._validation import nonnegative, positive, probability, integer

class Distribution(Protocol):
    @property
    def mean(self) -> float: ...
    @property
    def variance(self) -> float: ...
    def sample(self, rng: np.random.Generator, size: int) -> np.ndarray: ...

@dataclass(frozen=True)
class PoissonFrequency:
    """Poisson claim counts; rate is expected count per modeled period."""
    rate: float
    def __post_init__(self):
        nonnegative(self.rate, "rate")
    @property
    def mean(self): return self.rate
    @property
    def variance(self): return self.rate
    def sample(self, rng, size): return rng.poisson(self.rate, size)

@dataclass(frozen=True)
class NegativeBinomialFrequency:
    """Count of failures before r successes, with success probability p.

    r may be fractional; variance exceeds the mean.
    """
    r: float
    p: float
    def __post_init__(self):
        positive(self.r, "r")
        probability(self.p, "p")
    @property
    def mean(self): return self.r * (1-self.p) / self.p
    @property
    def variance(self): return self.mean / self.p
    def sample(self, rng, size): return rng.negative_binomial(self.r, self.p, size)

@dataclass(frozen=True)
class ExponentialSeverity:
    """Exponential claim amounts parameterized by mean (scale)."""
    scale: float
    def __post_init__(self):
        positive(self.scale, "scale")
    @property
    def mean(self): return self.scale
    @property
    def variance(self): return self.scale**2
    def sample(self, rng, size): return rng.exponential(self.scale, size)

@dataclass(frozen=True)
class GammaSeverity:
    """Gamma claim amounts parameterized by shape and scale, not rate."""
    shape: float
    scale: float
    def __post_init__(self):
        positive(self.shape, "shape")
        positive(self.scale, "scale")
    @property
    def mean(self): return self.shape * self.scale
    @property
    def variance(self): return self.shape * self.scale**2
    def sample(self, rng, size): return rng.gamma(self.shape, self.scale, size)

@dataclass(frozen=True)
class LognormalSeverity:
    """Lognormal claim amounts with natural-log mean mu and SD sigma."""
    mu: float
    sigma: float
    def __post_init__(self):
        from ._validation import real
        real(self.mu, "mu")
        positive(self.sigma, "sigma")
    @property
    def mean(self): return math.exp(self.mu + self.sigma**2/2)
    @property
    def variance(self): return math.expm1(self.sigma**2) * math.exp(2*self.mu + self.sigma**2)
    def sample(self, rng, size): return rng.lognormal(self.mu, self.sigma, size)

def aggregate_moments(frequency: Distribution, severity: Distribution):
    """Return (mean, variance) of ground-up compound losses.

    Assumes independent count N and iid severities X. Var(S) =
    E[N] Var(X) + Var(N) E[X]**2.
    """
    n, vn = nonnegative(frequency.mean, "count mean"), nonnegative(frequency.variance, "count variance")
    x, vx = nonnegative(severity.mean, "severity mean"), nonnegative(severity.variance, "severity variance")
    return n*x, n*vx + vn*x**2

def _layer_terms(deductible, limit):
    deductible = nonnegative(deductible, "deductible")
    if limit is not None:
        limit = nonnegative(limit, "limit")
    return deductible, limit

def apply_layer(losses, deductible=0, limit=None):
    """Per-loss payment min(max(loss - deductible, 0), limit).

    None means unlimited; limit is payable amount, not exhaustion point.
    Returns a NumPy array (0-dimensional for a scalar).
    """
    deductible, limit = _layer_terms(deductible, limit)
    losses = np.asarray(losses, dtype=float)
    if np.any(~np.isfinite(losses)) or np.any(losses < 0):
        raise ValueError("losses must be finite and nonnegative")
    paid = np.maximum(losses - deductible, 0)
    return paid if limit is None else np.minimum(paid, limit)

def simulate_aggregate(frequency: Distribution, severity: Distribution, trials=10_000,
                       *, seed=None, deductible=0, limit=None,
                       batch_size=10_000, max_claims_per_batch=2_000_000):
    """Simulate independent aggregate payments, returning one total per trial.

    Deductible and limit apply to each claim. Batches bound temporary
    allocation; a claim cap additionally protects against extreme frequencies.
    Reproducibility requires identical seed, parameters and batch size.
    """
    trials = integer(trials, "trials")
    batch_size = integer(batch_size, "batch_size")
    max_claims_per_batch = integer(max_claims_per_batch, "max_claims_per_batch")
    deductible, limit = _layer_terms(deductible, limit)
    rng = np.random.default_rng(seed)
    output = np.empty(trials)
    for start in range(0, trials, batch_size):
        count = min(batch_size, trials-start)
        counts = np.asarray(frequency.sample(rng, count))
        if counts.shape != (count,) or counts.dtype.kind not in "iu" or np.any(counts < 0):
            raise ValueError("frequency must return nonnegative integer counts")
        total = sum(map(int, counts))
        if total > max_claims_per_batch:
            raise ValueError("too many claims in batch; reduce batch_size or review frequency")
        if total == 0:
            output[start:start+count] = 0
            continue
        values = np.asarray(severity.sample(rng, total))
        if values.shape != (total,):
            raise ValueError("severity must return one loss per claim")
        paid = apply_layer(values, deductible, limit)
        groups = np.repeat(np.arange(count), counts.astype(np.intp))
        output[start:start+count] = np.bincount(groups, weights=paid, minlength=count)
    return output

def pure_premium(expected_loss, exposure=1):
    """Expected loss per unit of exposure; excludes expenses and risk load."""
    return nonnegative(expected_loss, "expected_loss") / positive(exposure, "exposure")
