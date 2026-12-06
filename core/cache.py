from django.core.cache.backends.db import DatabaseCache
from django.db import connections


class ExpiringDatabaseCache(DatabaseCache):
    """Retain live rate counters; cache pressure must not reset their budgets."""

    def _cull(self, db, cursor, now, num):
        connection = connections[db]
        table = connection.ops.quote_name(self._table)
        cursor.execute(
            f"DELETE FROM {table} WHERE expires < %s",
            [connection.ops.adapt_datetimefield_value(now)],
        )
