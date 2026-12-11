
import requests
import sqlite3
import os
import time
from datetime import datetime

from database import create_database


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

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "monitoring.db")


# -----------------------------------
# MONITOR WEBSITE
# -----------------------------------

def monitor_website(website):

    start_time = time.time()

    status_code = None
    response_time = None
    is_success = 0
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
            is_success = 1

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
    # SAVE RESULT TO DATABASE
    # -----------------------------------

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO website_checks
        (
            website_name,
            url,
            status_code,
            response_time,
            is_success,
            error_message,
            checked_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        website.replace("https://", "").replace("http://", ""),
        website,
        status_code,
        response_time,
        is_success,
        error_message,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    print("Database: Record saved")
    print("--------------------------------")


# -----------------------------------
# MONITORING LOOP
# -----------------------------------

def start_monitoring():

    create_database()

    print("\nWebsite monitoring started!")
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

            # Wait until 5 minutes have elapsed
            elapsed = time.time() - cycle_start
            wait_time = max(0, CHECK_INTERVAL - elapsed)

            print(
                f"Next monitoring cycle in "
                f"{wait_time:.0f} seconds."
            )

            time.sleep(wait_time)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")


# -----------------------------------
# MAIN
# -----------------------------------

if __name__ == "__main__":
    start_monitoring()
