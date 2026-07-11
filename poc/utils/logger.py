"""
Logger Utility.

Simple centralized logging utility that formats messages.
"""

from datetime import datetime
from typing import Dict, Any

def format_log(node: str, message: str) -> str:
    """
    Formats a log string.
    """
    timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    return f"[{timestamp}] [{node}] {message}"
