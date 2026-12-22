"""Deterministic, volume-weighted cumulative paid-loss chain ladder."""
from dataclasses import dataclass
import numpy as np
from ._validation import positive

@dataclass(frozen=True)
class ChainLadderResult:
    development_factors: np.ndarray
    completed_triangle: np.ndarray
    latest_paid: np.ndarray
    ultimate: np.ndarray
    reserves: np.ndarray

    @property
    def total_reserve(self):
        return float(self.reserves.sum())

def chain_ladder(triangle, *, tail_factor=1.0):
    """Estimate unpaid reserves from a square cumulative paid-loss triangle.

    Rows are origin periods oldest first; columns are development ages.
    Observed values occupy exactly the upper-left triangle; missing cells are
    np.nan. Observed values must be finite, nonnegative, and nondecreasing.
    Factors are ratios of sums over matched observed origin periods.
    tail_factor >= 1 projects beyond the final observed development age.
    No stochastic uncertainty, inflation adjustment or calendar effects.
    """
    tail_factor = positive(tail_factor, "tail_factor")
    if tail_factor < 1:
        raise ValueError("tail_factor must be >= 1")
    x = np.asarray(triangle, dtype=float)
    if x.ndim != 2 or x.shape[0] != x.shape[1] or x.shape[0] < 2:
        raise ValueError("triangle must be square with at least two rows")
    n = x.shape[0]
    observed = np.indices(x.shape).sum(axis=0) < n
    if np.any(~np.isfinite(x[observed])) or np.any(x[observed] < 0) or np.any(~np.isnan(x[~observed])):
        raise ValueError("expected finite nonnegative upper-left triangle and NaN elsewhere")
    for i in range(n):
        if np.any(np.diff(x[i, :n-i]) < 0):
            raise ValueError("cumulative paid losses must be nondecreasing")
    factors = []
    for j in range(n-1):
        rows = n-j-1
        denominator = float(x[:rows, j].sum())
        if denominator <= 0:
            raise ValueError(f"development age {j+1} has zero matched volume")
        factors.append(float(x[:rows, j+1].sum()) / denominator)
    completed = x.copy()
    latest = np.array([x[i, n-i-1] for i in range(n)])
    for i in range(n):
        for j in range(n-i, n):
            completed[i, j] = completed[i, j-1] * factors[j-1]
    ultimate = completed[:, -1] * tail_factor
    return ChainLadderResult(np.array(factors), completed, latest, ultimate, ultimate-latest)
