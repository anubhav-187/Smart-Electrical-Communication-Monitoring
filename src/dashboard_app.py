
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Smart Engineering Monitoring",
    page_icon="⚡",
    layout="wide"
)

# ---------------------------------
# PROJECT FILE PATHS
# ---------------------------------

DB_PATH = Path("data/processed/engineering_monitoring.db")
ANALYSIS_PATH = Path("data/processed/engineering_analysis.csv")
PREDICTION_PATH = Path("data/processed/maintenance_predictions.csv")

# ---------------------------------
# LOAD DATA
# ---------------------------------

@st.cache_data
def load_data():

    connection = sqlite3.connect(DB_PATH)

    monitoring = pd.read_sql_query(
        "SELECT * FROM transformer_monitoring",
        connection
    )

    connection.close()

    analysis = pd.read_csv(ANALYSIS_PATH)

    predictions = pd.read_csv(PREDICTION_PATH)

    return monitoring, analysis, predictions


# ---------------------------------
# DASHBOARD HEADER
# ---------------------------------

st.title("⚡ Smart Electrical & Communication Monitoring")
st.caption(
    "Transformer Performance Analysis and Maintenance Monitoring System"
)

# Check required files
required_files = [
    DB_PATH,
    ANALYSIS_PATH,
    PREDICTION_PATH
]

if not all(path.exists() for path in required_files):

    st.error("Required project data files are missing.")
    st.stop()

monitoring, analysis, predictions = load_data()

# ---------------------------------
# SIDEBAR FILTER
# ---------------------------------

st.sidebar.header("Dashboard Filters")

transformers = sorted(
    monitoring["transformer_id"].unique()
)

selected_transformer = st.sidebar.selectbox(
    "Select Transformer",
    ["All Transformers"] + transformers
)

if selected_transformer == "All Transformers":

    filtered_data = monitoring.copy()

else:

    filtered_data = monitoring[
        monitoring["transformer_id"] == selected_transformer
    ]

# Date filter
filtered_data["date"] = pd.to_datetime(
    filtered_data["date"]
)

st.sidebar.subheader("Date Range Filter")

min_date = filtered_data["date"].min().date()
max_date = filtered_data["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select monitoring period",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_data = filtered_data[
        (filtered_data["date"].dt.date >= start_date)
        &
        (filtered_data["date"].dt.date <= end_date)
    ]

# ---------------------------------
# KEY PERFORMANCE INDICATORS
# ---------------------------------

st.subheader("Engineering Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    len(filtered_data)
)

col2.metric(
    "Transformers",
    filtered_data["transformer_id"].nunique()
)

col3.metric(
    "Average Temperature",
    f"{filtered_data['temperature_c'].mean():.2f} °C"
)

col4.metric(
    "Average Load",
    f"{filtered_data['load_percent'].mean():.2f}%"
)

st.divider()

# ---------------------------------
# ELECTRICAL PERFORMANCE
# ---------------------------------

st.subheader("Electrical Performance Analysis")

col1, col2 = st.columns(2)

with col1:

    st.write("Average Transformer Temperature")

    temperature_data = (
        filtered_data.groupby("transformer_id")[
            "temperature_c"
        ].mean()
    )

    st.bar_chart(temperature_data)

with col2:

    st.write("Average Transformer Load")

    load_data = (
        filtered_data.groupby("transformer_id")[
            "load_percent"
        ].mean()
    )

    st.bar_chart(load_data)

# ---------------------------------
# COMMUNICATION PERFORMANCE
# ---------------------------------

st.divider()

st.subheader("Communication Network Analysis")

col1, col2 = st.columns(2)

with col1:

    st.write("Average Network Latency")

    latency_data = (
        filtered_data.groupby("transformer_id")[
            "network_latency_ms"
        ].mean()
    )

    st.bar_chart(latency_data)

with col2:

    st.write("Average Packet Loss")

    packet_data = (
        filtered_data.groupby("transformer_id")[
            "packet_loss_percent"
        ].mean()
    )

    st.bar_chart(packet_data)

# ---------------------------------
# MAINTENANCE PRIORITY
# ---------------------------------

st.divider()

st.subheader("Maintenance Priority Analysis")

priority_counts = (
    filtered_data["maintenance_priority"]
    .value_counts()
    .reindex(["HIGH", "MEDIUM", "NORMAL"], fill_value=0)
)

st.bar_chart(priority_counts)

st.write("Maintenance Priority Summary")

priority_table = (
    priority_counts
    .rename("Record Count")
    .rename_axis("Priority")
    .reset_index()
)

st.dataframe(
    priority_table,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------
# ML PREDICTIONS
# ---------------------------------

st.divider()

st.subheader("Machine Learning Maintenance Predictions")

st.dataframe(
    predictions,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------
# RAW MONITORING DATA
# ---------------------------------

st.divider()

st.subheader("Transformer Monitoring Records")

st.dataframe(
    filtered_data,
    use_container_width=True,
    hide_index=True
)


# Download filtered engineering data

csv_data = filtered_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Engineering Data (CSV)",
    data=csv_data,
    file_name="engineering_monitoring_data.csv",
    mime="text/csv"
)


st.caption(
    "Note: This dashboard uses simulated engineering data. "
    "ML classifications are demonstrations, not verified fault diagnoses."
)

st.success("Engineering monitoring dashboard loaded successfully!")
