
import pandas as pd
from database import get_database


def load_data():
    """Load monitoring records from Supabase."""

    try:
        supabase = get_database()

        all_records = []
        start = 0
        batch_size = 1000

        while True:
            response = (
                supabase.table("website_checks")
                .select(
                    "website_name, url, status_code, "
                    "response_time, is_success, "
                    "error_message, checked_at"
                )
                .order("checked_at", desc=False)
                .range(start, start + batch_size - 1)
                .execute()
            )

            records = response.data or []
            all_records.extend(records)

            if len(records) < batch_size:
                break

            start += batch_size

        df = pd.DataFrame(all_records)

        if df.empty:
            return pd.DataFrame(columns=[
                "website_name",
                "url",
                "status_code",
                "response_time",
                "is_success",
                "error_message",
                "checked_at"
            ])

        return df

    except Exception as error:
        print("Error loading Supabase data:", error)
        return None


def perform_analysis():
    """Perform website monitoring analysis."""

    df = load_data()

    if df is None:
        print("Unable to load monitoring data.")
        return

    if df.empty:
        print("No monitoring records available.")
        return

    total_checks = len(df)
    successful_checks = int(df["is_success"].sum())
    failed_checks = total_checks - successful_checks

    uptime = (successful_checks / total_checks) * 100

    average_response_time = pd.to_numeric(
        df["response_time"],
        errors="coerce"
    ).mean()

    print("\n========== UPTIME360 ANALYSIS ==========")

    print("\nOVERALL SUMMARY")
    print("--------------------------------")
    print("Total Checks:", total_checks)
    print("Successful Checks:", successful_checks)
    print("Failed Checks:", failed_checks)
    print("Uptime:", round(uptime, 2), "%")
    print("Average Response Time:",
          round(average_response_time, 2), "ms")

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

    print("\nAnalysis completed!")


if __name__ == "__main__":
    perform_analysis()
