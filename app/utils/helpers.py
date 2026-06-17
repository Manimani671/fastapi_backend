"""Helper utility functions"""
from datetime import datetime
from typing import Any, Dict


def get_timestamp() -> str:
    """Get current timestamp in ISO format."""
    return datetime.utcnow().isoformat()


def paginate(items: list, skip: int = 0, limit: int = 10):
    """Paginate a list of items."""
    return items[skip : skip + limit]


def format_response(data: Any, message: str = None) -> Dict[str, Any]:
    """Format API response with data and timestamp."""
    response = {"data": data}
    if message:
        response["message"] = message
    response["timestamp"] = get_timestamp()
    return response

