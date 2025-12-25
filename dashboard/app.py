import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# -------------------------
# DB CONNECTION
# -------------------------
@st.cache_resource
def get_engine():
    return create_engine(
        "mysql+mysqlconnector://root:123456@localhost/urban_mobility_dw"
    )

engine = get_engine()

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="Istanbul Rail Systems Dashboard",
    layout="wide"
)

st.title("🚇 Istanbul Rail Systems Passenger Analysis (2024)")

# -------------------------
# SIDEBAR FILTERS
# -------------------------
st.sidebar.header("🔍 Filters")

# Month filter
month_query = "SELECT DISTINCT month FROM dim_time ORDER BY month;"
months = pd.read_sql(month_query, engine)["month"].tolist()
selected_month = st.sidebar.selectbox("Select Month", months)

# Station filter
station_query = "SELECT DISTINCT station_name FROM dim_station ORDER BY station_name;"
stations = pd.read_sql(station_query, engine)["station_name"].tolist()
selected_stations = st.sidebar.multiselect(
    "Select Station(s)",
    stations,
    default=stations
)

# SQL helper for station filter
station_filter_sql = "', '".join(selected_stations)

# Layout
col1, col2 = st.columns(2)

# -------------------------
# QUERY 1: TOP STATIONS (FILTERED)
# -------------------------
query_station = f"""
SELECT s.station_name, SUM(f.passenger_count) AS total_passengers
FROM fact_mobility f
JOIN dim_station s ON f.station_id = s.station_id
JOIN dim_time t ON f.time_id = t.time_id
WHERE t.month = '{selected_month}'
AND s.station_name IN ('{station_filter_sql}')
GROUP BY s.station_name
ORDER BY total_passengers DESC
LIMIT 10;
"""

df_station = pd.read_sql(query_station, engine)

with col1:
    st.subheader("📍 Top 10 Busiest Stations")
    st.bar_chart(df_station.set_index("station_name"))

# -------------------------
# QUERY 2: AGE GROUP DISTRIBUTION (FILTERED)
# -------------------------
query_age = f"""
SELECT a.age_group, SUM(f.passenger_count) AS total_passengers
FROM fact_mobility f
JOIN dim_age_group a ON f.age_group_id = a.age_group_id
JOIN dim_station s ON f.station_id = s.station_id
JOIN dim_time t ON f.time_id = t.time_id
WHERE t.month = '{selected_month}'
AND s.station_name IN ('{station_filter_sql}')
GROUP BY a.age_group;
"""

df_age = pd.read_sql(query_age, engine)

with col2:
    st.subheader("👥 Passenger Distribution by Age Group")
    st.bar_chart(df_age.set_index("age_group"))

# -------------------------
# QUERY 3: MONTHLY TREND (STATION FILTERED)
# -------------------------
query_time = f"""
SELECT t.month, SUM(f.passenger_count) AS total_passengers
FROM fact_mobility f
JOIN dim_time t ON f.time_id = t.time_id
JOIN dim_station s ON f.station_id = s.station_id
WHERE s.station_name IN ('{station_filter_sql}')
GROUP BY t.month
ORDER BY t.month;
"""

df_time = pd.read_sql(query_time, engine)

st.divider()
st.subheader("📅 Monthly Passenger Trends")
st.line_chart(df_time.set_index("month"))

# -------------------------
# QUERY 4: MAP (FILTERED)
# -------------------------
query_map = f"""
SELECT 
    s.station_name,
    s.latitude,
    s.longitude,
    SUM(f.passenger_count) AS total_passengers
FROM fact_mobility f
JOIN dim_station s ON f.station_id = s.station_id
JOIN dim_time t ON f.time_id = t.time_id
WHERE t.month = '{selected_month}'
AND s.station_name IN ('{station_filter_sql}')
AND s.latitude IS NOT NULL
AND s.longitude IS NOT NULL
GROUP BY s.station_name, s.latitude, s.longitude;
"""

df_map = pd.read_sql(query_map, engine)

st.divider()
st.subheader("🗺️ Station-Based Passenger Density Map")

if not df_map.empty:
    map_df = df_map.rename(
        columns={"latitude": "lat", "longitude": "lon"}
    )

    map_df["size"] = (
        map_df["total_passengers"]
        / map_df["total_passengers"].max()
        * 1000
    )

    st.map(map_df)
else:
    st.warning("No data available for selected filters.")
