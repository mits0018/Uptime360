
import os
from dotenv import load_dotenv
from supabase import create_client

# Load local .env file (for VS Code)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

_supabase_client = None


def get_credentials():
    """Read credentials from Streamlit Cloud or local .env."""

    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    # Read Streamlit Cloud secrets if environment variables are absent
    try:
        import streamlit as st

        if not supabase_url:
            supabase_url = st.secrets.get("SUPABASE_URL")

        if not supabase_key:
            supabase_key = st.secrets.get("SUPABASE_KEY")

    except Exception:
        pass

    if not supabase_url or not supabase_key:
        raise ValueError(
            "Supabase credentials missing. "
            "Check your .env file or Streamlit Secrets."
        )

    return supabase_url, supabase_key


def get_database():
    """Create and return the Supabase client."""

    global _supabase_client

    if _supabase_client is None:
        supabase_url, supabase_key = get_credentials()

        _supabase_client = create_client(
            supabase_url,
            supabase_key
        )

    return _supabase_client


def create_database():
    """Verify the Supabase connection and table."""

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
