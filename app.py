
import streamlit as st
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import st_autorefresh
from analysis import load_data


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Uptime360 | Website Monitoring",
    page_icon="🌐",
    layout="wide"
)

st_autorefresh(
    interval=60000,
    key="uptime360_refresh"
)


# -----------------------------------
# HEADER
# -----------------------------------

st.title("🌐 Uptime360")

st.subheader(
    "Website Uptime & Performance Monitoring System"
)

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
# LOAD SUPABASE DATA
# -----------------------------------

with st.spinner("Loading monitoring data from Supabase..."):
    df = load_data()


if df is None:
    st.error(
        "Unable to load monitoring data from Supabase. "
        "Please check your database connection."
    )
    st.stop()


if df.empty:
    st.warning(
        "No monitoring data found. Start the monitoring engine "
        "to collect website records."
    )
    st.stop()


# -----------------------------------
# DATA PREPARATION
# -----------------------------------

df["is_success"] = (
    df["is_success"].fillna(False).astype(bool)
)

df["response_time"] = pd.to_numeric(
    df["response_time"],
    errors="coerce"
)

df["checked_at"] = pd.to_datetime(
    df["checked_at"],
    errors="coerce",
    utc=True
)

df = df.sort_values("checked_at")


# -----------------------------------
# OVERALL METRICS
# -----------------------------------

total_checks = len(df)

successful_checks = int(df["is_success"].sum())

failed_checks = total_checks - successful_checks

uptime = (
    successful_checks / total_checks
) * 100 if total_checks else 0

average_response = df["response_time"].mean()

total_websites = df["website_name"].nunique()


st.subheader("📊 Overall Monitoring Statistics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Checks",
    total_checks
)

col2.metric(
    "Successful Checks",
    successful_checks
)

col3.metric(
    "Failed Checks",
    failed_checks
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Overall Uptime",
    f"{uptime:.2f}%"
)

col5.metric(
    "Average Response Time",
    f"{average_response:.2f} ms"
    if pd.notna(average_response)
    else "N/A"
)

col6.metric(
    "Websites Monitored",
    total_websites
)

st.divider()


# -----------------------------------
# WEBSITE-WISE ANALYSIS
# -----------------------------------

st.subheader("🌍 Website-wise Performance")

website_analysis = df.groupby(
    "website_name"
).agg(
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
    use_container_width=True,
    hide_index=True
)

st.divider()


# -----------------------------------
# AVERAGE RESPONSE TIME CHART
# -----------------------------------

st.subheader("⚡ Average Response Time")

fig_response = px.bar(
    website_analysis,
    x="website_name",
    y="average_response_time",
    color="website_name",
    labels={
        "website_name": "Website",
        "average_response_time": "Response Time (ms)"
    },
    title="Average Response Time by Website"
)

st.plotly_chart(
    fig_response,
    use_container_width=True
)


# -----------------------------------
# UPTIME COMPARISON CHART
# -----------------------------------

st.subheader("📈 Website Uptime Comparison")

fig_uptime = px.bar(
    website_analysis,
    x="website_name",
    y="uptime_percentage",
    color="website_name",
    labels={
        "website_name": "Website",
        "uptime_percentage": "Uptime (%)"
    },
    title="Uptime Percentage by Website"
)

fig_uptime.update_yaxes(
    range=[0, 100]
)

st.plotly_chart(
    fig_uptime,
    use_container_width=True
)


# -----------------------------------
# RESPONSE TIME TREND
# -----------------------------------

st.subheader("📉 Response Time Trend")

trend_data = df.dropna(
    subset=["checked_at", "response_time"]
).copy()

if not trend_data.empty:

    fig_trend = px.line(
        trend_data,
        x="checked_at",
        y="response_time",
        color="website_name",
        markers=True,
        labels={
            "checked_at": "Check Time",
            "response_time": "Response Time (ms)",
            "website_name": "Website"
        },
        title="Website Response Time Over Time"
    )

    st.plotly_chart(
        fig_trend,
        use_container_width=True
    )

else:
    st.info("No response time trend data available.")


# -----------------------------------
# RECENT MONITORING RECORDS
# -----------------------------------

st.subheader("🕒 Recent Monitoring Records")

recent_records = df.sort_values(
    "checked_at",
    ascending=False
).head(50).copy()

recent_records["status"] = recent_records[
    "is_success"
].map({
    True: "Online",
    False: "Failed"
})

recent_records["checked_at"] = (
    recent_records["checked_at"].dt.strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )
)

display_columns = [
    "website_name",
    "status",
    "status_code",
    "response_time",
    "checked_at",
    "error_message"
]

st.dataframe(
    recent_records[display_columns],
    use_container_width=True,
    hide_index=True
)


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Uptime360 | Monitor • Analyse • Improve | "
    "Python | Supabase | Pandas | Streamlit | Plotly"
)
