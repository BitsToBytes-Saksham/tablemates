"""Policy values approved in IMPLEMENTATION.md §6.0."""

from datetime import timedelta

SEATS_MAX, SEATS_MIN, MIN_RECIPROCAL, ADULT_AGE = 6, 4, 2, 18
SEATING_BEFORE = timedelta(hours=48)
HOLD_FOR = timedelta(hours=12)
REVEAL_BEFORE = timedelta(hours=24)
TABLE_LENGTH = timedelta(minutes=90)
PICK_WINDOW_AFTER_END = timedelta(hours=24)
MAX_PICKS = 2
PRICE_PAISE, GST_RATE_ASSUMED, FREE_FIRST_TABLE_CREDITS = 29_900, 0.18, 1
SANDBOX_IDLE_EXPIRY = timedelta(days=7)
MESSAGE_MAX_CHARS = 500
HIGH_SEVERITY = {"sexual", "impersonation", "threat", "minor"}
REPORT_CATEGORIES = {
    "sexual": "Sexual content or harassment",
    "impersonation": "Impersonation or fake profile",
    "threat": "Threats or I feel unsafe",
    "minor": "May be under 18",
    "spam": "Spam or scam",
    "rude": "Rude or disrespectful",
    "other": "Something else",
}
EMERGENCY_NUMBER = "112"
HOST_CODE_DEMO = "4821"
RATE_LIMITS = {
    "sandbox_create_per_ip_hour": 30,
    "messages_per_member_minute": 10,
    "reports_per_member_hour": 10,
}
RATE_LIMIT_WINDOWS = {
    "sandbox_create_per_ip_hour": timedelta(hours=1),
    "messages_per_member_minute": timedelta(minutes=1),
    "reports_per_member_hour": timedelta(hours=1),
}
SANDBOX_PURGE_BATCH = 100
CLOCK_SKIP_PADDING = timedelta(minutes=1)
PROFILE_LINE_MAX_CHARS = 120
