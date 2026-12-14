
import pandas as pd
from database import get_database


def load_data():
    """Load website monitoring records from Supabase."""

    try:
        supabase = get_database()

        response = (
            supabase.table("website_checks")
            .select(
                "website_name, url, status_code, "
                "response_time, is_success, "
                "error_message, checked_at"
            )
            .order("checked_at", desc=True)
            .execute()
        )

        data = response.data

        if not data:
            return pd.DataFrame(columns=[
                "website_name",
                "url",
                "status_code",
                "response_time",
                "is_success",
                "error_message",
                "checked_at"
            ])

        df = pd.DataFrame(data)

        df["is_success"] = (
            df["is_success"].fillna(False).astype(bool)
        )

        df["response_time"] = pd.to_numeric(
            df["response_time"], errors="coerce"
        )

        df["checked_at"] = pd.to_datetime(
            df["checked_at"], errors="coerce", utc=True
        )

        return df

    except Exception as error:
        print("Error loading Supabase data:", error)
        return None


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
        print(
            "Average Response Time:",
            round(average_response_time, 2),
            "ms"
        )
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

    print(website_analysis.round(2).to_string())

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
            slowest_website,
            "average_response_time"
        ]

        print("Website:", slowest_website)
        print(
            "Average Response Time:",
            round(slowest_time, 2),
            "ms"
        )

    else:
        print("Response time data is not available.")

    print("\nAnalysis completed!")


if __name__ == "__main__":
    perform_analysis()
