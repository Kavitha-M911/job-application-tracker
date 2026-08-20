from datetime import datetime
from models import VALID_STAGES


def validate_required(value, field_name):
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field_name} cannot be empty.")
    return value


def validate_date(value, field_name="Date", allow_empty=False):
    value = str(value).strip()
    if allow_empty and value == "":
        return ""
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        raise ValueError(f"{field_name} must be in YYYY-MM-DD format.")


def validate_stage(stage):
    stage = str(stage).strip().title()
    if stage not in VALID_STAGES:
        raise ValueError(
            "Invalid stage. Choose one of: " + ", ".join(VALID_STAGES)
        )
    return stage


def validate_application_id(value):
    value = str(value).strip().upper()
    if not value:
        raise ValueError("Application ID cannot be empty.")
    return value


def validate_positive_integer(value, field_name="Value"):
    try:
        number = int(value)
    except (ValueError, TypeError):
        raise ValueError(f"{field_name} must be a positive integer.")
    if number <= 0:
        raise ValueError(f"{field_name} must be a positive integer.")
    return number
