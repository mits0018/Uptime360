
import sqlite3
import os
import pandas as pd


# Get the project folder and database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "monitoring.db")


def load_data():

    if not os.path.exists(DB_PATH):
        print("Database not found. Run monitor.py first.")
        return None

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
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df


def perform_analysis():

    df = load_data()

    if df is None or df.empty:
        print("No monitoring records available.")
        return

    total_checks = len(df)
    successful_checks = int(df["is_success"].sum())
    failed_checks = total_checks - successful_checks

    uptime = (successful_checks / total_checks) * 100

    average_response_time = df["response_time"].mean()

    print("\n========== WEBSITE MONITORING ANALYSIS ==========")

    print("\nOVERALL SUMMARY")
    print("--------------------------------")
    print("Total Checks:", total_checks)
    print("Successful Checks:", successful_checks)
    print("Failed Checks:", failed_checks)
    print("Uptime Percentage:", round(uptime, 2), "%")

    if pd.notna(average_response_time):
        print("Average Response Time:", round(average_response_time, 2), "ms")
    else:
        print("Average Response Time: Not available")

    print("\nWEBSITE-WISE ANALYSIS")
    print("--------------------------------")

    website_analysis = df.groupby("website_name").agg(
        total_checks=("is_success", "count"),
        successful_checks=("is_success", "sum"),
        average_response_time=("response_time", "mean")
    )

    website_analysis["failed_checks"] = (
        website_analysis["total_checks"]
        - website_analysis["successful_checks"]
    )

    website_analysis["uptime_percentage"] = (
        website_analysis["successful_checks"]
        / website_analysis["total_checks"]
    ) * 100

    print(
        website_analysis.round(2).to_string()
    )

    print("\nSLOWEST WEBSITE")
    print("--------------------------------")

    valid_response_times = website_analysis[
        website_analysis["average_response_time"].notna()
    ]

    if not valid_response_times.empty:
        slowest_website = valid_response_times[
            "average_response_time"
        ].idxmax()

        slowest_time = valid_response_times.loc[
            slowest_website, "average_response_time"
        ]

        print("Website:", slowest_website)
        print("Average Response Time:", round(slowest_time, 2), "ms")
    else:
        print("Response time data is not available.")

    print("\nAnalysis completed!")


if __name__ == "__main__":
    perform_analysis()
