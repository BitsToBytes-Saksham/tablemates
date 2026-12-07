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
SEATING_SHAPES = ((SEATS_MAX, MIN_RECIPROCAL + 1), (SEATS_MAX, MIN_RECIPROCAL),
                  (SEATS_MAX - 1, MIN_RECIPROCAL), (SEATS_MIN, MIN_RECIPROCAL))
SEATING_SEARCH_BUDGET = 200_000
SEATING_REASONS = {
    "CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT": "Others with the same preferences have waited longer. You're #{position} in the queue for this table. Paying can't move anyone up.",
    "NO_VALID_TABLE_UNDER_CONSTRAINTS": "We couldn't form a table that fits everyone's stated preferences this time.",
    "NO_COMPATIBLE_MEMBERS_IN_POOL": "Not enough members yet who match your preferences for this table.",
    "RESTRICTED": "Your account is under review.",
    "INACTIVE": "You weren't active for this table.",
    "UNDER_18": "Tables are for adults aged 18 or older.",
    "NOT_REQUESTED": "You haven't requested this table.",
    "UNDETERMINED_SEARCH_LIMIT": "We couldn't finish finding a table within this demo's search limit. A seat is not guaranteed.",
}
AGE_BAND_YEARS = 3
REPORT_NOTE_MAX_CHARS = 500
APPEAL_MAX_CHARS = 500
SAFETY_REVIEW_COPY = "A person reviews every report (target at launch: within 24 hours). In this demo, the moderator persona plays that role."
CONVERSATION_PROMPTS = (
    "What's a small thing you're looking forward to?",
    "Which book, film or song have you enjoyed lately?",
    "What would your ideal unhurried Sunday look like?",
    "What's a hobby you'd like to try?",
    "What food could you happily talk about for ten minutes?",
    "What's a skill you're learning, however slowly?",
    "Which everyday place makes you feel at home?",
    "What's a good recommendation a friend gave you?",
    "What was the last thing that made you laugh?",
    "What's a small tradition you enjoy?",
    "What kind of day leaves you feeling recharged?",
    "What's a question you wish people asked more often?",
)
