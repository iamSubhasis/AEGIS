
import math
from functools import wraps


def ensure_finite_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)

            if not math.isfinite(result):
                raise OverflowError

            return result

        except (OverflowError, ZeroDivisionError) as error:
            raise ValueError(
                "Calculation exceeds supported numerical limits."
            ) from error

    return wrapper


def validate_inputs(principal, rate, years, frequency=1):
    values = {
        "Principal": principal,
        "Rate": rate,
        "Duration": years,
        "Frequency": frequency
    }

    for name, value in values.items():
        if type(value) not in (int, float):
            raise ValueError(f"{name} must be a number.")

        try:
            finite = math.isfinite(value)
        except OverflowError as error:
            raise ValueError(
                f"{name} exceeds supported numerical limits."
            ) from error

        if not finite:
            raise ValueError(f"{name} must be finite.")

    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if years < 0:
        raise ValueError("Duration cannot be negative.")

    if type(frequency) is not int or frequency <= 0:
        raise ValueError("Frequency must be a positive integer.")

    if rate <= -100:
        raise ValueError("Interest rate must be greater than -100%.")

    return True


@ensure_finite_result
def simple_interest(principal, rate, years):
    validate_inputs(principal, rate, years)

    return principal * rate * years / 100


@ensure_finite_result
def future_value(principal, rate, years, frequency=1):
    validate_inputs(principal, rate, years, frequency)

    if principal == 0 or years == 0 or rate == 0:
        return principal

    r = (rate / 100) / frequency
    exponent = frequency * years * math.log1p(r)

    return principal * math.exp(exponent)


@ensure_finite_result
def compound_interest(principal, rate, years, frequency=1):
    return future_value(principal, rate, years, frequency) - principal


@ensure_finite_result
def present_value(amount, rate, years, frequency=1):
    validate_inputs(amount, rate, years, frequency)

    if amount == 0 or years == 0 or rate == 0:
        return amount

    r = (rate / 100) / frequency
    exponent = frequency * years * math.log1p(r)

    return amount * math.exp(-exponent)


@ensure_finite_result
def inflation_adjusted_value(amount, inflation, years):
    return present_value(amount, inflation, years)


@ensure_finite_result
def real_return(rate, inflation):
    validate_inputs(0, rate, 0)
    validate_inputs(0, inflation, 0)

    r = rate / 100
    i = inflation / 100

    return ((r - i) / (1 + i)) * 100


@ensure_finite_result
def recurring_contribution(payment, rate, years, frequency=12):
    validate_inputs(payment, rate, years, frequency)

    r = (rate / 100) / frequency
    n = years * frequency

    if not math.isclose(n, round(n), rel_tol=0, abs_tol=1e-9):
        raise ValueError(
            "Number of contribution periods must be whole."
        )

    n = round(n)

    if payment == 0 or n == 0:
        return 0

    if r == 0:
        return payment * n

    return payment * math.expm1(n * math.log1p(r)) / r


def investment_growth(principal, rate, years, inflation=0, frequency=1):
    validate_inputs(principal, rate, years, frequency)
    validate_inputs(principal, inflation, years)

    if type(years) is not int:
        raise ValueError(
            "Growth duration must be a whole number of years."
        )

    if years > 1000:
        raise ValueError(
            "Growth duration cannot exceed 1000 years."
        )

    growth = []

    for year in range(years + 1):
        nominal = future_value(
            principal, rate, year, frequency
        )

        real = inflation_adjusted_value(
            nominal, inflation, year
        )

        growth.append({
            "year": year,
            "nominal": nominal,
            "real": real
        })

    return growth
