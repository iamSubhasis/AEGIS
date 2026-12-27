def simple_interest(principal, rate, years):
    return (principal * rate * years) / 100


def compound_interest(principal, rate, years, frequency):
    r = rate / 100
    amount = principal * (1 + r / frequency) ** (frequency * years)
    return amount - principal


def future_value(principal, rate, years, frequency=1):
    r = rate / 100
    return principal * (1 + r / frequency) ** (frequency * years)


def present_value(amount, rate, years, frequency=1):
    r = rate / 100
    return amount / (1 + r / frequency) ** (frequency * years)


def inflation_adjusted_value(amount, inflation, years):
    i = inflation / 100
    return amount / (1 + i) ** years


def real_return(rate, inflation):
    r = rate / 100
    i = inflation / 100
    return ((1 + r) / (1 + i) - 1) * 100


def recurring_contribution(payment, rate, years, frequency=12):
    r = rate / (100 * frequency)
    n = years * frequency

    if r == 0:
        return payment * n

    return payment * ((1 + r) ** n - 1) / r


def investment_growth(principal, rate, years, inflation=0, frequency=1):
    growth = []

    for year in range(years + 1):
        nominal = future_value(principal, rate, year, frequency)
        real = inflation_adjusted_value(nominal, inflation, year)

        growth.append({
            "year": year,
            "nominal": nominal,
            "real": real
        })

    return growth

def validate_inputs(principal, rate, years, frequency=1):
    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if years < 0:
        raise ValueError("Duration cannot be negative.")

    if frequency <= 0:
        raise ValueError("Compounding frequency must be positive.")

    if rate <= -100:
        raise ValueError("Interest rate must be greater than -100%.")

    return True