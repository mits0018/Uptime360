
import requests
import time
from datetime import datetime, timezone

from database import create_database, save_website_check


# -----------------------------------
# CONFIGURATION
# -----------------------------------

WEBSITES = [
    "https://www.google.com",
    "https://www.youtube.com",
    "https://www.wikipedia.org",
    "https://www.github.com",
    "https://www.amazon.in"
]

CHECK_INTERVAL = 300  # 5 minutes
TIMEOUT = 10


# -----------------------------------
# MONITOR WEBSITE
# -----------------------------------

def monitor_website(website):

    start_time = time.time()

    status_code = None
    response_time = None
    is_success = False
    error_message = None

    try:
        response = requests.get(
            website,
            timeout=TIMEOUT
        )

        response_time = round(
            (time.time() - start_time) * 1000, 2
        )

        status_code = response.status_code

        if 200 <= status_code < 400:
            is_success = True

        print("Website:", website)
        print("Status Code:", status_code)
        print("Response Time:", response_time, "ms")

    except requests.exceptions.RequestException as error:

        response_time = round(
            (time.time() - start_time) * 1000, 2
        )

        error_message = str(error)

        print("Website:", website)
        print("Status: Failed")
        print("Error:", error_message)

    # -----------------------------------
    # SAVE RESULT TO SUPABASE
    # -----------------------------------

    try:
        website_name = (
            website.replace("https://", "")
                   .replace("http://", "")
        )

        checked_at = datetime.now(
            timezone.utc
        ).isoformat()

        save_website_check(
            website_name=website_name,
            url=website,
            status_code=status_code,
            response_time=response_time,
            is_success=is_success,
            error_message=error_message,
            checked_at=checked_at
        )

        print("Database: Record saved to Supabase")

    except Exception as error:
        print("Database: Failed to save record")
        print("Database Error:", error)

    print("--------------------------------")


# -----------------------------------
# MONITORING LOOP
# -----------------------------------

def start_monitoring():

    create_database()

    print("\nUptime360 monitoring started!")
    print("Database: Supabase")
    print("Check interval: 5 minutes")
    print("Press CTRL + C to stop monitoring.\n")

    try:

        while True:

            print("\n========== NEW MONITORING CYCLE ==========")
            print("Time:", datetime.now())

            cycle_start = time.time()

            for website in WEBSITES:
                monitor_website(website)

            print("Monitoring cycle completed.")

            elapsed = time.time() - cycle_start

            wait_time = max(
                0,
                CHECK_INTERVAL - elapsed
            )

            print(
                f"Next monitoring cycle in "
                f"{wait_time:.0f} seconds."
            )

            time.sleep(wait_time)

    except KeyboardInterrupt:

        print("\nUptime360 monitoring stopped.")


# -----------------------------------
# MAIN
# -----------------------------------

if __name__ == "__main__":
    start_monitoring()
