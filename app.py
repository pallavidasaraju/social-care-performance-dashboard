import plotly.express as px
import streamlit as st

from sample_data import build_dashboard_frame, build_indicator_pipeline, build_service_dataset


st.set_page_config(page_title="Social Care Performance Dashboard", layout="wide")

st.title("Social Care Performance Dashboard")
st.caption("POC for KPI tracking, dashboard views, and impact reporting in a care-sector performance framework.")

services = build_service_dataset()
indicators = build_indicator_pipeline(services)
dashboard = build_dashboard_frame(services)

col1, col2, col3 = st.columns(3)
col1.metric("Service Records", len(services))
col2.metric("Regions", services["region"].nunique())
col3.metric("Indicators", indicators["indicator"].nunique())

st.subheader("Service KPI Dataset")
st.dataframe(services, use_container_width=True)

st.subheader("Indicator Pipeline")
st.dataframe(indicators, use_container_width=True)

chart = px.bar(
    services,
    x="region",
    y="kpi_value",
    color="kpi_name",
    barmode="group",
    title="KPI Performance by Region",
)
st.plotly_chart(chart, use_container_width=True)

st.subheader("Regional Summary")
st.dataframe(dashboard["region_summary"], use_container_width=True)
