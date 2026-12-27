import math

from finance import (
    simple_interest,
    compound_interest,
    future_value,
    present_value,
    inflation_adjusted_value,
    real_return,
    recurring_contribution,
    investment_growth
)


def display_menu():
    print("\n" + "=" * 48)
    print("          AEGIS | Financial Engine")
    print("=" * 48)
    print("1. Simple Interest")
    print("2. Compound Interest")
    print("3. Future Value")
    print("4. Present Value")
    print("5. Inflation-Adjusted Value")
    print("6. Real Return")
    print("7. Recurring Contribution")
    print("8. Investment Growth")
    print("0. Exit")
    print("=" * 48)


def get_number(prompt, minimum=None, exclusive=False):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value):
                print("Error: Enter a finite number.")
                continue

            if minimum is not None:
                if exclusive and value <= minimum:
                    print(f"Error: Value must be greater than {minimum}.")
                    continue

                if not exclusive and value < minimum:
                    print(f"Error: Value must be at least {minimum}.")
                    continue

            return value

        except ValueError:
            print("Error: Enter a valid number.")


def get_integer(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))

            if value < minimum:
                print(f"Error: Value must be at least {minimum}.")
                continue

            return value

        except ValueError:
            print("Error: Enter a valid whole number.")



def get_investment_inputs():
    principal = get_number("Principal amount: ", minimum=0)
    rate = get_number(
        "Annual interest rate (%): ",
        minimum=-100,
        exclusive=True
    )
    years = get_number("Duration (years): ", minimum=0)

    return principal, rate, years


def main():
    while True:
        try:
            display_menu()
            choice = input("Select an option: ").strip()

            if choice == "0":
                print("AEGIS session terminated.")
                break

            if choice == "1":
                p, r, t = get_investment_inputs()
                result = simple_interest(p, r, t)
                print(f"Simple interest: {result:,.2f}")

            elif choice == "2":
                p, r, t = get_investment_inputs()
                n = get_integer("Compounding frequency: ", minimum=1)

                result = compound_interest(p, r, t, n)

                print(f"Compound interest: {result:,.2f}")
                print(f"Final amount: {p + result:,.2f}")

            elif choice == "3":
                p, r, t = get_investment_inputs()
                n = get_integer("Compounding frequency: ", minimum=1)

                result = future_value(p, r, t, n)
                print(f"Future value: {result:,.2f}")

            elif choice == "4":
                amount = get_number("Future amount: ", minimum=0)
                rate = get_number("Annual discount rate (%): ",
                                  minimum=-100, exclusive=True)
                years = get_number("Duration (years): ", minimum=0)
                n = get_integer("Compounding frequency: ", minimum=1)

                result = present_value(amount, rate, years, n)
                print(f"Present value: {result:,.2f}")

            elif choice == "5":
                amount = get_number("Future amount: ", minimum=0)
                inflation = get_number("Annual inflation rate (%): ",
                                       minimum=-100, exclusive=True)
                years = get_number("Duration (years): ", minimum=0)

                result = inflation_adjusted_value(
                    amount, inflation, years
                )

                print(f"Inflation-adjusted value: {result:,.2f}")

            elif choice == "6":
                rate = get_number("Nominal return (%): ",
                                  minimum=-100, exclusive=True)
                inflation = get_number("Inflation rate (%): ",
                                       minimum=-100, exclusive=True)

                result = real_return(rate, inflation)
                print(f"Real return: {result:.2f}%")

            elif choice == "7":
                payment = get_number("Contribution per period: ",
                                     minimum=0)
                rate = get_number("Annual interest rate (%): ",
                                  minimum=-100, exclusive=True)
                years = get_number("Duration (years): ", minimum=0)
                frequency = get_integer("Contributions per year: ",
                                        minimum=1)

                result = recurring_contribution(
                    payment, rate, years, frequency
                )

                total = payment * round(years * frequency)

                print(f"Total contributions: {total:,.2f}")
                print(f"Investment earnings: {result - total:,.2f}")
                print(f"Final value: {result:,.2f}")

            elif choice == "8":
                principal = get_number("Principal amount: ", minimum=0)
                rate = get_number("Annual interest rate (%): ",
                                  minimum=-100, exclusive=True)
                years = get_integer("Duration (whole years): ",
                                    minimum=0)
                inflation = get_number("Annual inflation rate (%): ",
                                       minimum=-100, exclusive=True)
                frequency = get_integer("Compounding frequency: ",
                                        minimum=1)

                growth = investment_growth(
                    principal, rate, years, inflation, frequency
                )

                print(f"\n{'Year':<8}{'Nominal':>18}{'Real':>18}")
                print("-" * 44)

                for record in growth:
                    print(
                        f"{record['year']:<8}"
                        f"{record['nominal']:>18,.2f}"
                        f"{record['real']:>18,.2f}"
                    )

            else:
                print("Invalid option. Please select 0-8.")

        except ValueError as error:
            print(f"Error: {error}")

        except (KeyboardInterrupt, EOFError):
            print("\nOperation cancelled.")
            break


if __name__ == "__main__":
    main()