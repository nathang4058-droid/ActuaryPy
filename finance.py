"""Time value of money with effective rates per payment period."""
from dataclasses import dataclass
import math
from ._validation import real, nonnegative, positive, integer

def _rate(rate):
    rate = real(rate, "rate")
    if rate <= -1:
        raise ValueError("effective rate must exceed -1")
    return rate

def present_value(amount, rate, periods):
    """Discount a single amount over a nonnegative number of periods."""
    return real(amount, "amount") * math.exp(-nonnegative(periods, "periods") * math.log1p(_rate(rate)))

def future_value(amount, rate, periods):
    """Accumulate a single amount over a nonnegative number of periods."""
    return real(amount, "amount") * math.exp(nonnegative(periods, "periods") * math.log1p(_rate(rate)))

def annuity_present_value(payment, rate, periods, *, due=False):
    """Present value of level payments at period ends (or starts if due=True)."""
    payment, rate, periods = real(payment, "payment"), _rate(rate), integer(periods, "periods", 0)
    factor = periods if rate == 0 else -math.expm1(-periods * math.log1p(rate)) / rate
    return payment * factor * (1 + rate if due else 1)

def cashflow_present_value(cashflows, rate):
    """Present value of an iterable of cash flows starting at time zero."""
    rate = _rate(rate)
    return math.fsum(present_value(c, rate, t) for t, c in enumerate(cashflows))

@dataclass(frozen=True)
class LoanPayment:
    period: int
    payment: float
    interest: float
    principal: float
    balance: float

def loan_schedule(principal, rate, periods):
    """Fixed-payment amortization schedule, without currency rounding."""
    principal = positive(principal, "principal")
    rate, periods = _rate(rate), integer(periods, "periods")
    payment = principal / annuity_present_value(1, rate, periods)
    balance = principal
    rows = []
    for t in range(1, periods + 1):
        interest = balance * rate
        actual_payment = balance + interest if t == periods else payment
        repaid = actual_payment - interest
        balance = 0.0 if t == periods else balance - repaid
        rows.append(LoanPayment(t, actual_payment, interest, repaid, balance))
    return rows
