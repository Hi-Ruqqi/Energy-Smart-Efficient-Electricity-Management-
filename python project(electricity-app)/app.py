import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EnergySmart",
    page_icon="⚡",
    layout="wide"
)

# Initialize session data
if "appliances" not in st.session_state:
    st.session_state.appliances = []

st.markdown("""
<style>
.stApp {
    background-color: #333333;
}
h1 {
    color: #12345a;
}
div[data-testid="stMetric"] {
    background: #2d4a36;
    padding: 20px;
    border-radius: 12px;
    border-left: 4px solid #28a66a;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("⚡ EnergySmart")
st.subheader("Efficient Electricity Management")
st.write("Monitor. Control. Conserve.")
st.divider()

# Sidebar
st.sidebar.title("🌱 EnergySmart")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Appliance", "Appliance Details", "Energy Tips", "About"]
)

rate = st.sidebar.number_input(
    "Electricity Rate (₹ per unit)",
    min_value=0.0,
    value=7.0,
    step=0.5
)

# Calculation function
def calculate_usage():
    return sum(
        item["watts"] * item["hours"] / 1000
        for item in st.session_state.appliances
    )

daily_usage = calculate_usage()
monthly_usage = daily_usage * 30
monthly_bill = monthly_usage * rate
carbon = monthly_usage * 0.7

# Dashboard
if page == "Dashboard":

    st.header("📊 Electricity Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Daily Usage",
        f"{daily_usage:.2f} kWh"
    )

    col2.metric(
        "Monthly Usage",
        f"{monthly_usage:.2f} kWh"
    )

    col3.metric(
        "Estimated Bill",
        f"₹{monthly_bill:.2f}"
    )

    col4.metric(
        "CO₂ Emissions",
        f"{carbon:.2f} kg"
    )

    st.divider()

    st.subheader("📈 Weekly Electricity Consumption")

    days = ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"]

    factors = [0.85, 0.95, 0.90, 1.10, 1.0, 1.2, 0.8]

    weekly_data = pd.DataFrame({
        "Day": days,
        "Energy Consumption": [
            daily_usage * factor for factor in factors
        ]
    })

    st.bar_chart(
        weekly_data.set_index("Day")
    )

    st.subheader("💡 Energy Summary")

    if daily_usage == 0:
        st.info("Add appliances to start monitoring electricity usage.")
    elif daily_usage > 10:
        st.warning("Your daily electricity consumption is high. Try saving energy.")
    else:
        st.success("Your estimated daily electricity consumption is within 10 units.")

# Add Appliance
elif page == "Add Appliance":

    st.header("🔌 Add Electrical Appliance")

    with st.form("appliance_form"):

        name = st.text_input(
            "Appliance Name",
            placeholder="Example: Fan"
        )

        watts = st.number_input(
            "Power Rating (Watts)",
            min_value=1,
            max_value=10000,
            value=75
        )

        hours = st.number_input(
            "Hours Used Per Day",
            min_value=0.0,
            max_value=24.0,
            value=8.0,
            step=0.5
        )

        submitted = st.form_submit_button(
            "Add Appliance"
        )

        if submitted:
            if name.strip():
                st.session_state.appliances.append({
                    "name": name.strip(),
                    "watts": watts,
                    "hours": hours
                })

                st.success(
                    f"{name} added successfully!"
                )
            else:
                st.error("Please enter an appliance name.")

# Appliance Details
elif page == "Appliance Details":

    st.header("📋 Appliance Details")

    if st.session_state.appliances:

        df = pd.DataFrame(
            st.session_state.appliances
        )

        df["Daily Units (kWh)"] = (
            df["watts"] * df["hours"] / 1000
        )

        df.columns = [
            "Appliance",
            "Power (Watts)",
            "Hours Per Day",
            "Daily Units (kWh)"
        ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Delete Appliance")

        names = [
            f"{i+1}. {item['name']}"
            for i, item in enumerate(
                st.session_state.appliances
            )
        ]

        selected = st.selectbox(
            "Select Appliance",
            names
        )

        if st.button("Delete Selected Appliance"):
            index = names.index(selected)

            st.session_state.appliances.pop(index)

            st.success("Appliance deleted!")

            st.rerun()

        st.download_button(
            "Download Appliance Report",
            df.to_csv(index=False),
            file_name="electricity_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No appliances added yet.")

# Energy Tips
elif page == "Energy Tips":

    st.header("🌿 Smart Energy-Saving Tips")

    tips = [
        "💡 Switch off lights when not in use.",
        "🔌 Unplug electrical devices when not needed.",
        "❄️ Use air conditioners efficiently.",
        "☀️ Use natural sunlight during daytime.",
        "🌱 Purchase energy-efficient appliances.",
        "⚡ Monitor electricity consumption regularly.",
        "🌀 Use fans instead of AC when possible.",
        "🔋 Avoid unnecessary charging of devices."
    ]

    for tip in tips:
        st.success(tip)

    st.subheader("Your Energy Saving Goal")

    target = st.slider(
        "Set daily electricity consumption target (kWh)",
        1, 30, 10
    )

    if daily_usage <= target:
        st.success("Congratulations! You are meeting your energy goal.")
    else:
        st.warning(
            f"Reduce daily usage by {daily_usage-target:.2f} kWh "
            "to meet your target."
        )

# About
elif page == "About":

    st.header("ℹ️ About EnergySmart")

    st.write("""
    EnergySmart is an Efficient Electricity Management
    project developed to help users monitor and understand
    their electricity consumption.

    **Main Objectives:**

    1. Monitor electricity consumption.
    2. Calculate appliance-wise energy usage.
    3. Estimate monthly electricity bills.
    4. Display electricity consumption charts.
    5. Estimate carbon emissions.
    6. Encourage energy conservation.

    **Technologies Used:**

    - Python
    - Streamlit
    - Pandas
    - Data Visualization
    """)

    st.success("Save Energy, Save Money, Save Earth! 🌍")

st.divider()

st.caption(
    "© 2026 EnergySmart | Efficient Electricity Management"
)

st.caption(
    "Note: Usage and bill figures are estimates based on manually entered data. "
    "CO₂ uses an illustrative factor of 0.7 kg/kWh."
)