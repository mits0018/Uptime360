
import os
import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_autorefresh import st_autorefresh


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Uptime360 | Website Monitoring",
    page_icon="🌐",
    layout="wide"
)

# Refresh dashboard every 60 seconds
st_autorefresh(
    interval=60 * 1000,
    key="dashboard_refresh"
)


# -----------------------------------
# DATABASE CONFIGURATION
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "monitoring.db")


# -----------------------------------
# LOAD DATA
# -----------------------------------

def load_data():

    if not os.path.exists(DB_PATH):
        return pd.DataFrame()

    conn = sqlite3.connect(DB_PATH)

    query = """
        SELECT
            website_name,
            url,
            status_code,
            response_time,
            is_success,
            error_message,
            checked_at
        FROM website_checks
        ORDER BY checked_at DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df


# -----------------------------------
# DASHBOARD HEADER
# -----------------------------------

st.title("🌐 Uptime360")

st.subheader("Website Uptime & Performance Monitoring System")

st.write(
    "Monitor website availability, track response times, "
    "detect failures and analyse performance in one place."
)

st.caption(
    "Automated monitoring every 5 minutes | "
    "Dashboard refreshes every 60 seconds"
)

st.divider()


# -----------------------------------
# LOAD MONITORING RECORDS
# -----------------------------------

df = load_data()

if df.empty:

    st.warning(
        "No monitoring data found. Start the monitoring engine first."
    )

    st.stop()


df["checked_at"] = pd.to_datetime(
    df["checked_at"],
    errors="coerce"
)


# -----------------------------------
# OVERALL METRICS
# -----------------------------------

total_checks = len(df)

successful_checks = int(df["is_success"].sum())

failed_checks = total_checks - successful_checks

uptime_percentage = (
    successful_checks / total_checks
) * 100

average_response_time = df["response_time"].mean()

total_websites = df["website_name"].nunique()


st.subheader("Overall Monitoring Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Checks", total_checks)

col2.metric("Successful Checks", successful_checks)

col3.metric("Failed Checks", failed_checks)

col4.metric("Uptime", f"{uptime_percentage:.2f}%")


col5, col6 = st.columns(2)

col5.metric(
    "Average Response Time",
    f"{average_response_time:.2f} ms"
    if pd.notna(average_response_time)
    else "N/A"
)

col6.metric("Websites Monitored", total_websites)

st.divider()


# -----------------------------------
# WEBSITE-WISE ANALYSIS
# -----------------------------------

st.subheader("Website-wise Performance")

website_analysis = df.groupby("website_name").agg(
    total_checks=("is_success", "count"),
    successful_checks=("is_success", "sum"),
    average_response_time=("response_time", "mean")
).reset_index()

website_analysis["failed_checks"] = (
    website_analysis["total_checks"]
    - website_analysis["successful_checks"]
)

website_analysis["uptime_percentage"] = (
    website_analysis["successful_checks"]
    / website_analysis["total_checks"]
) * 100

st.dataframe(
    website_analysis.round(2),
    width="stretch",
    hide_index=True
)

st.divider()


# -----------------------------------
# RESPONSE TIME CHART
# -----------------------------------

st.subheader("Average Response Time by Website")

response_chart = px.bar(
    website_analysis,
    x="website_name",
    y="average_response_time",
    color="website_name",
    labels={
        "website_name": "Website",
        "average_response_time": "Response Time (ms)"
    }
)

st.plotly_chart(
    response_chart,
    width="stretch"
)


# -----------------------------------
# UPTIME CHART
# -----------------------------------

st.subheader("Website Uptime Comparison")

uptime_chart = px.bar(
    website_analysis,
    x="website_name",
    y="uptime_percentage",
    color="website_name",
    labels={
        "website_name": "Website",
        "uptime_percentage": "Uptime (%)"
    }
)

uptime_chart.update_yaxes(range=[0, 100])

st.plotly_chart(
    uptime_chart,
    width="stretch"
)


# -----------------------------------
# RESPONSE TIME TREND
# -----------------------------------

st.subheader("Response Time Trend")

trend_data = df.dropna(
    subset=["checked_at", "response_time"]
).sort_values("checked_at")

if not trend_data.empty:

    trend_chart = px.line(
        trend_data,
        x="checked_at",
        y="response_time",
        color="website_name",
        markers=True,
        labels={
            "checked_at": "Check Time",
            "response_time": "Response Time (ms)",
            "website_name": "Website"
        }
    )

    st.plotly_chart(
        trend_chart,
        width="stretch"
    )

else:
    st.info("Response-time data is not available yet.")


# -----------------------------------
# RECENT MONITORING RECORDS
# -----------------------------------

st.subheader("Recent Monitoring Records")

st.dataframe(
    df.head(50),
    width="stretch",
    hide_index=True
)


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Uptime360 | Monitor • Analyse • Improve | "
    "Python | SQLite | Pandas | Streamlit | Plotly"
)
