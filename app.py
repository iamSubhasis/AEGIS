
import streamlit as st
import pandas as pd
import altair as alt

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


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AEGIS | Financial Intelligence",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("AEGIS")
st.caption("Financial Risk Intelligence & Optimization Platform")
st.divider()


# SIDEBAR NAVIGATION

st.sidebar.title("Financial Engine")

operation = st.sidebar.radio(
    "Select an operation",
    [
        "Simple Interest",
        "Compound Interest",
        "Future Value",
        "Present Value",
        "Inflation-Adjusted Value",
        "Real Return",
        "Recurring Contribution",
        "Investment Growth"
    ]
)

st.sidebar.divider()
st.sidebar.caption("AEGIS | V0.1 Development")

st.header(operation)

input_col, result_col = st.columns(2, gap="large")


# REUSABLE INPUT FUNCTIONS

def amount_input(label="Principal amount"):
    return st.number_input(
        label,
        min_value=0.0,
        value=10000.0,
        step=1000.0
    )


def rate_input(label="Annual interest rate (%)"):
    return st.number_input(
        label,
        min_value=-99.99,
        value=8.0,
        step=0.5
    )


def duration_input(whole=False):
    if whole:
        return st.number_input(
            "Duration (years)",
            min_value=0,
            value=5,
            step=1
        )

    return st.number_input(
        "Duration (years)",
        min_value=0.0,
        value=5.0,
        step=0.5
    )


def frequency_input(label="Compounding frequency", default=1):
    return st.number_input(
        label,
        min_value=1,
        value=default,
        step=1
    )


def inflation_input():
    return st.number_input(
        "Annual inflation rate (%)",
        min_value=-99.99,
        value=5.0,
        step=0.5
    )


# INPUT PANEL

with input_col:
    st.subheader("Input Parameters")

    with st.form("financial_inputs"):

        if operation == "Simple Interest":
            p = amount_input()
            r = rate_input()
            t = duration_input()

        elif operation in ("Compound Interest", "Future Value"):
            p = amount_input()
            r = rate_input()
            t = duration_input()
            n = frequency_input()

        elif operation == "Present Value":
            p = amount_input("Future amount")
            r = rate_input("Annual discount rate (%)")
            t = duration_input()
            n = frequency_input()

        elif operation == "Inflation-Adjusted Value":
            p = amount_input("Future amount")
            i = inflation_input()
            t = duration_input()

        elif operation == "Real Return":
            r = rate_input("Nominal return (%)")
            i = inflation_input()

        elif operation == "Recurring Contribution":
            p = amount_input("Contribution per period")
            r = rate_input()
            t = duration_input()
            n = frequency_input("Contributions per year", 12)

        elif operation == "Investment Growth":
            p = amount_input()
            r = rate_input()
            t = duration_input(whole=True)
            i = inflation_input()
            n = frequency_input()

        calculate = st.form_submit_button(
            "Calculate",
            use_container_width=True
        )


# RESULTS PANEL

with result_col:
    st.subheader("Financial Results")

    if not calculate:
        st.info("Enter your parameters and select Calculate.")

    else:
        try:

            # SIMPLE INTEREST

            if operation == "Simple Interest":
                result = simple_interest(p, r, t)

                st.metric(
                    "Interest earned",
                    f"{result:,.2f}"
                )

                st.metric(
                    "Final amount",
                    f"{p + result:,.2f}"
                )

            # COMPOUND INTEREST

            elif operation == "Compound Interest":
                result = compound_interest(p, r, t, n)

                st.metric(
                    "Interest earned",
                    f"{result:,.2f}"
                )

                st.metric(
                    "Final amount",
                    f"{p + result:,.2f}"
                )

            # FUTURE VALUE

            elif operation == "Future Value":
                result = future_value(p, r, t, n)

                st.metric(
                    "Future value",
                    f"{result:,.2f}"
                )

            # PRESENT VALUE

            elif operation == "Present Value":
                result = present_value(p, r, t, n)

                st.metric(
                    "Present value",
                    f"{result:,.2f}"
                )

            # INFLATION-ADJUSTED VALUE

            elif operation == "Inflation-Adjusted Value":
                result = inflation_adjusted_value(p, i, t)

                st.metric(
                    "Purchasing power",
                    f"{result:,.2f}"
                )

            # REAL RETURN

            elif operation == "Real Return":
                result = real_return(r, i)

                st.metric(
                    "Real annual return",
                    f"{result:.2f}%"
                )

            # RECURRING CONTRIBUTION

            elif operation == "Recurring Contribution":
                result = recurring_contribution(p, r, t, n)

                total = p * round(t * n)
                earnings = result - total

                st.metric(
                    "Total contributions",
                    f"{total:,.2f}"
                )

                st.metric(
                    "Investment earnings",
                    f"{earnings:,.2f}"
                )

                st.metric(
                    "Final value",
                    f"{result:,.2f}"
                )

            # INVESTMENT GROWTH

            elif operation == "Investment Growth":
                growth = investment_growth(p, r, t, i, n)

                df = pd.DataFrame(growth)

                final_nominal = growth[-1]["nominal"]
                final_real = growth[-1]["real"]

                earnings = final_nominal - p
                inflation_impact = final_nominal - final_real

                metric_col1, metric_col2 = st.columns(2)

                with metric_col1:
                    st.metric(
                        "Final nominal value",
                        f"{final_nominal:,.2f}"
                    )

                    st.metric(
                        "Investment earnings",
                        f"{earnings:,.2f}"
                    )

                with metric_col2:
                    st.metric(
                        "Final real value",
                        f"{final_real:,.2f}"
                    )

                    st.metric(
                        "Inflation impact",
                        f"{inflation_impact:,.2f}"
                    )

                st.divider()

                # INVESTMENT GROWTH CHART

                st.subheader("Investment Growth Analysis")

                chart_data = df.melt(
                    id_vars=["year"],
                    value_vars=["nominal", "real"],
                    var_name="value_type",
                    value_name="amount"
                )

                chart = alt.Chart(chart_data).mark_line(
                    point=True,
                    strokeWidth=3
                ).encode(
                    x=alt.X(
                        "year:Q",
                        title="Investment Year"
                    ),
                    y=alt.Y(
                        "amount:Q",
                        title="Investment Value"
                    ),
                    color=alt.Color(
                        "value_type:N",
                        title="Value Type",
                        scale=alt.Scale(
                            domain=["nominal", "real"],
                            range=["#38BDF8", "#F59E0B"]
                        )
                    ),
                    tooltip=[
                        alt.Tooltip(
                            "year:Q",
                            title="Year"
                        ),
                        alt.Tooltip(
                            "value_type:N",
                            title="Type"
                        ),
                        alt.Tooltip(
                            "amount:Q",
                            title="Value",
                            format=",.2f"
                        )
                    ]
                ).properties(
                    height=350
                ).interactive()

                st.altair_chart(
                    chart,
                    use_container_width=True
                )

                # ANNUAL FINANCIAL RECORDS

                st.subheader("Annual Growth Records")

                st.dataframe(
                    df.round(2),
                    hide_index=True,
                    use_container_width=True
                )

                # CSV EXPORT

                st.download_button(
                    label="Download Growth Report (CSV)",
                    data=df.to_csv(index=False),
                    file_name="aegis_investment_growth.csv",
                    mime="text/csv",
                    on_click="ignore"
                )

        except ValueError as error:
            st.error(str(error))


# FOOTER

st.divider()

st.caption(
    "AEGIS is an educational financial research platform. "
    "Calculations are based on simplified financial models."
)
