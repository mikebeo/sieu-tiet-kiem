import streamlit as st

# ==========================================
# FINORA - Streamlit Savings Calculator
# ==========================================

# Reference dataset based on the NCB deposit interest rates
# supplied in the original FINORA notebook.
# Reference date: Q1 2024
# These are historical reference rates, not guaranteed current rates.

NCB_RATES = {
    1: 4.60,
    3: 4.75,
    6: 5.60,
    9: 5.60,
    12: 5.80,
    18: 6.20,
    24: 6.30,
    36: 6.30
}


# ==========================================
# FINANCIAL CALCULATION FUNCTIONS
# ==========================================

def calculate_simple_interest(principal, rate_pct, months):
    """
    Calculate simple interest.
    Formula: A = P * (1 + r * t)
    """
    time_years = months / 12.0
    rate_decimal = rate_pct / 100.0

    final_amount = principal * (1 + rate_decimal * time_years)
    interest_earned = final_amount - principal

    return final_amount, interest_earned


def calculate_compound_interest(principal, rate_pct, months):
    """
    Calculate compound interest using the annual-compounding formula.
    Formula: A = P * (1 + r) ** t

    Fractional years are calculated mathematically.
    """
    time_years = months / 12.0
    rate_decimal = rate_pct / 100.0

    final_amount = principal * ((1 + rate_decimal) ** time_years)
    interest_earned = final_amount - principal

    return final_amount, interest_earned


# ==========================================
# STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FINORA | Savings Calculator",
    page_icon="💰",
    layout="centered"
)

st.title("💰 FINORA")
st.subheader("Your Personal Savings Calculator")
st.write(
    "Estimate the future value of your savings using bank reference "
    "rates or a custom annual interest rate."
)

st.divider()


# ==========================================
# INPUT SECTION
# ==========================================

st.header("1. Enter Your Savings Details")

with st.form("savings_calculator_form"):

    principal = st.number_input(
        "Initial Deposit",
        min_value=0.01,
        value=10_000_000.00,
        step=100_000.00,
        format="%.2f",
        help="Enter the amount of money you plan to deposit."
    )

    rate_mode = st.radio(
        "Interest Rate Mode",
        options=["Bank-Based Interest Rate (NCB)", "Custom Interest Rate"],
        help=(
            "Bank-Based Mode uses the NCB reference dataset included in this "
            "project. Custom Mode lets you enter your own annual rate."
        )
    )

    if rate_mode == "Bank-Based Interest Rate (NCB)":
        available_terms = sorted(NCB_RATES.keys())

        months = st.selectbox(
            "Savings Duration",
            options=available_terms,
            format_func=lambda month: f"{month} month(s)"
        )

        rate_pct = NCB_RATES[months]

        st.info(
            f"Reference annual interest rate for {months} month(s): "
            f"**{rate_pct:.2f}%**"
        )

    else:
        months = st.number_input(
            "Savings Duration (Months)",
            min_value=1,
            value=3,
            step=1
        )

        rate_pct = st.number_input(
            "Custom Annual Interest Rate (% per year)",
            min_value=0.0,
            value=1.0,
            step=0.1,
            format="%.2f",
            help="For example, enter 6.0 for 6% per year."
        )

    calculation_method = st.radio(
        "Interest Calculation Method",
        options=["Simple Interest", "Compound Interest"],
        horizontal=True
    )

    submitted = st.form_submit_button(
        "Calculate Savings",
        type="primary",
        use_container_width=True
    )


# ==========================================
# RESULTS SECTION
# ==========================================

if submitted:

    # Validate the input values.
    if principal <= 0:
        st.error("The initial deposit must be greater than zero.")

    elif months <= 0:
        st.error("The savings duration must be at least one month.")

    elif rate_pct < 0:
        st.error("The annual interest rate cannot be negative.")

    else:
        # Perform the selected financial calculation.
        if calculation_method == "Simple Interest":
            final_amount, interest_earned = calculate_simple_interest(
                principal, rate_pct, months
            )
        else:
            final_amount, interest_earned = calculate_compound_interest(
                principal, rate_pct, months
            )

        st.divider()
        st.header("2. FINORA Results")

        # Display the selected savings plan.
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="Initial Deposit",
                value=f"{principal:,.2f}"
            )

        with col2:
            st.metric(
                label="Annual Interest Rate",
                value=f"{rate_pct:.2f}%"
            )

        st.write(f"**Interest Rate Mode:** {rate_mode}")
        st.write(f"**Interest Calculation:** {calculation_method}")
        st.write(f"**Savings Duration:** {months} month(s)")

        if rate_mode == "Bank-Based Interest Rate (NCB)":
            st.write("**Bank Reference:** National Citizen Bank (NCB)")
        else:
            st.write("**Bank Reference:** N/A (Custom Plan)")

        st.subheader("Financial Summary")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.metric(
                label="Total Interest Earned",
                value=f"{interest_earned:,.2f}"
            )

        with result_col2:
            st.metric(
                label="Final Balance Received",
                value=f"{final_amount:,.2f}",
                delta=f"{interest_earned:,.2f} interest"
            )

        st.success("Savings calculation completed successfully!")

        # Explain the calculation assumptions.
        with st.expander("View Calculation Details"):
            time_years = months / 12.0
            rate_decimal = rate_pct / 100.0

            st.write(f"**Principal (P):** {principal:,.2f}")
            st.write(f"**Annual rate (r):** {rate_decimal:.6f}")
            st.write(f"**Time (t):** {months} / 12 = {time_years:.4f} year(s)")

            if calculation_method == "Simple Interest":
                st.latex(r"A = P(1 + rt)")
                st.write(
                    "Simple interest is calculated only on the original "
                    "principal."
                )
            else:
                st.latex(r"A = P(1 + r)^t")
                st.write(
                    "Compound interest uses the annual-compounding formula. "
                    "Fractional-year durations are calculated mathematically."
                )

        if rate_mode == "Bank-Based Interest Rate (NCB)":
            st.warning(
                "The NCB rates in this project are based on the reference "
                "dataset labelled Q1 2024. They are historical reference "
                "figures, not verified current bank quotations. Actual rates "
                "and deposit conditions may differ."
            )

        st.caption(
            "FINORA is an educational financial simulation. It does not "
            "include taxes, fees, early-withdrawal penalties, or special "
            "promotional conditions."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()
st.caption("FINORA | Personal Savings Calculator | Built with Python and Streamlit")
