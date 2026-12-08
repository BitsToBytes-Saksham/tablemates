from decimal import Decimal

from core import policy


def public_policy(request):
    """Keep policy-dependent copy aligned with the same values used by services."""
    return {"seat_count": policy.SEATS_MAX, "minimum_seats": policy.SEATS_MIN,
            "seat_price": Decimal(policy.PRICE_PAISE) / 100, "pick_limit": policy.MAX_PICKS,
            "expiry_days": policy.SANDBOX_IDLE_EXPIRY.days, "adult_age": policy.ADULT_AGE,
            "seating_hours": int(policy.SEATING_BEFORE.total_seconds() / 3600),
            "hold_hours": int(policy.HOLD_FOR.total_seconds() / 3600),
            "reveal_hours": int(policy.REVEAL_BEFORE.total_seconds() / 3600),
            "table_minutes": int(policy.TABLE_LENGTH.total_seconds() / 60),
            "pick_hours": int(policy.PICK_WINDOW_AFTER_END.total_seconds() / 3600),
            "emergency_number": policy.EMERGENCY_NUMBER, "review_copy": policy.SAFETY_REVIEW_COPY,
            "report_categories": policy.REPORT_CATEGORIES.values(), "demo_host_code": policy.HOST_CODE_DEMO}
