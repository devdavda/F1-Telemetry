import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

# ---------------------------------
# Configuration
# ---------------------------------
st.set_page_config(page_title="F1 Telemetry Comparison", layout="wide")
st.title("🏁 F1 Telemetry Comparison Dashboard")

API_BASE = "http://127.0.0.1:8000/api"  # Update if backend runs elsewhere

# ---------------------------------
# Sidebar: Session Selection
# ---------------------------------
st.sidebar.header("Session Settings")
year = st.sidebar.number_input("Select Year", min_value=2018, max_value=2025, value=2024)
race = st.sidebar.text_input("Enter Race Name (e.g., Bahrain Grand Prix)", "Bahrain Grand Prix")
session = st.sidebar.selectbox("Select Session", ["R", "Q", "FP1", "FP2", "FP3"], index=0)

# ---------------------------------
# Load Drivers
# ---------------------------------
if "drivers" not in st.session_state:
    st.session_state["drivers"] = []

if st.sidebar.button("🔄 Load Drivers"):
    st.session_state["drivers"] = []
    try:
        with st.spinner("Fetching drivers from backend..."):
            resp = requests.get(f"{API_BASE}/drivers/{year}/{race}/{session}", timeout=60)
        if resp.status_code == 200:
            st.session_state["drivers"] = resp.json()
            if not st.session_state["drivers"]:
                st.warning("No drivers found for this session.")
            else:
                st.success(f"Loaded {len(st.session_state['drivers'])} drivers successfully!")
        else:
            st.error(f"Failed to fetch drivers: {resp.text}")
    except Exception as e:
        st.error(f"Error fetching drivers: {e}")

# ---------------------------------
# Driver Selection
# ---------------------------------
if st.session_state["drivers"]:
    col1, col2 = st.columns(2)
    driver1 = col1.selectbox("Select Driver 1", st.session_state["drivers"], index=0)
    driver2 = col2.selectbox(
        "Select Driver 2",
        st.session_state["drivers"],
        index=1 if len(st.session_state["drivers"]) > 1 else 0,
    )

    # ---------------------------------
    # Metric Selection
    # ---------------------------------
    metrics = ["Speed", "Throttle", "Brake", "RPM", "nGear", "DRS"]
    metric = st.selectbox("Select Metric", metrics)

    # ---------------------------------
    # Compare Button
    # ---------------------------------
    if st.button("📊 Compare Drivers"):
        with st.spinner("Fetching telemetry comparison data..."):
            try:
                params = {
                    "year": year,
                    "race": race,
                    "session": session,
                    "driver1": driver1,
                    "driver2": driver2,
                }
                res = requests.get(f"{API_BASE}/compare", params=params)
                if res.status_code == 200:
                    data = res.json()
                    df = pd.DataFrame(data)

                    if df.empty:
                        st.warning("No telemetry data available for these drivers.")
                    else:
                        # Plot average telemetry per lap
                        fig = go.Figure()

                        d1_df = df[df["Driver"] == driver1]
                        d2_df = df[df["Driver"] == driver2]

                        if metric not in df.columns:
                            st.warning(f"{metric} not available in telemetry data.")
                        else:
                            fig.add_trace(
                                go.Scatter(
                                    x=d1_df["LapNumber"],
                                    y=d1_df[metric],
                                    mode="lines+markers",
                                    name=driver1,
                                    line=dict(width=2),
                                )
                            )
                            fig.add_trace(
                                go.Scatter(
                                    x=d2_df["LapNumber"],
                                    y=d2_df[metric],
                                    mode="lines+markers",
                                    name=driver2,
                                    line=dict(width=2),
                                )
                            )
                            fig.update_layout(
                                title=f"{metric} Comparison per Lap — {driver1} vs {driver2}",
                                xaxis_title="Lap Number",
                                yaxis_title=f"Average {metric}",
                                template="plotly_dark",
                                height=600,
                                legend=dict(orientation="h", y=-0.2),
                            )
                            st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error(f"Compare API error: {res.status_code} - {res.text}")
            except Exception as e:
                st.error(f"Error: {e}")
else:
    st.info("👈 Select session details and click 'Load Drivers' to begin.")
