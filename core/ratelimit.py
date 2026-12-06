"""Fixed-window limits shared through Django's database cache."""

import hashlib
import time

from django.conf import settings
from django.core.cache import cache
from django.db import connection, transaction

from core import policy


def client_ip(request):
    """Use the hosting proxy's client address in the plan's specified order."""
    return (request.META.get("HTTP_X_REAL_IP")
            or request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip()
            or request.META.get("REMOTE_ADDR", "unknown"))


def allow_action(name, identity):
    """Consume one slot atomically; simulated time cannot reset an IP limit."""
    seconds = int(policy.RATE_LIMIT_WINDOWS[name].total_seconds())
    key = f"limit:{name}:{hashlib.sha256(str(identity).encode()).hexdigest()}:{int(time.time()) // seconds}"
    cache.add(key, 0, timeout=seconds + 1)
    with transaction.atomic():
        if connection.vendor == "postgresql":
            table = connection.ops.quote_name(settings.CACHES["default"]["LOCATION"])
            with connection.cursor() as cursor:
                cursor.execute(f"SELECT cache_key FROM {table} WHERE cache_key = %s FOR UPDATE", [cache.make_key(key)])
        count = cache.get(key)
        if count is None or count >= policy.RATE_LIMITS[name]:
            return False
        cache.set(key, count + 1, timeout=seconds + 1)
        return True
