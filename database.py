
import os
from dotenv import load_dotenv
from supabase import create_client

# Load environment variables from .env
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

_supabase_client = None


def get_database():
    """Connect to the Supabase database."""

    global _supabase_client

    if _supabase_client is None:

        if not SUPABASE_URL or not SUPABASE_KEY:
            raise ValueError(
                "Supabase credentials missing. "
                "Check your .env file."
            )

        _supabase_client = create_client(
            SUPABASE_URL,
            SUPABASE_KEY
        )

    return _supabase_client


def create_database():
    """Check the connection and verify the monitoring table."""

    try:
        supabase = get_database()

        supabase.table("website_checks").select(
            "id"
        ).limit(1).execute()

        print("Supabase connected successfully!")
        print("Website checks table is ready.")

        return supabase

    except Exception as error:
        print("Database connection failed:", error)
        raise


def save_website_check(
    website_name,
    url,
    status_code,
    response_time,
    is_success,
    error_message,
    checked_at
):
    """Save a website monitoring result to Supabase."""

    supabase = get_database()

    record = {
        "website_name": website_name,
        "url": url,
        "status_code": status_code,
        "response_time": response_time,
        "is_success": bool(is_success),
        "error_message": error_message,
        "checked_at": checked_at
    }

    response = supabase.table(
        "website_checks"
    ).insert(record).execute()

    return response
