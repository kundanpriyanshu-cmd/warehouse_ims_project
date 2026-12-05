import os
import math


def sanitize_int(raw_input: str, field_name: str = "value") -> int:
    if raw_input is None:
        raise ValueError(f"Invalid integer input for {field_name}: {raw_input!r}")
    try:
        value = int(raw_input.strip())
    except (AttributeError, TypeError, ValueError):
        raise ValueError(f"Invalid integer input for {field_name}: {raw_input!r}")
    return value


def sanitize_float(raw_input: str, field_name: str = "value") -> float:
    if raw_input is None:
        raise ValueError(f"Invalid numeric input for {field_name}: {raw_input!r}")
    try:
        value = float(raw_input.strip())
    except (AttributeError, TypeError, ValueError):
        raise ValueError(f"Invalid numeric input for {field_name}: {raw_input!r}")
    if not math.isfinite(value):
        raise ValueError(f"Invalid numeric input for {field_name}: {raw_input!r}")
    return value


def get_warehouse_api_key() -> str:
    # Loads secret from environment variable instead of hardcoding in source
    return os.getenv("WAREHOUSE_API_KEY", "NOT_CONFIGURED")