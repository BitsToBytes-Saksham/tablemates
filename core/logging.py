import logging


class PrivacyFormatter(logging.Formatter):
    """Log status, route name and exception class, never request values or exception text."""

    def format(self, record):
        request = getattr(record, "request", None)
        route = getattr(getattr(request, "resolver_match", None), "url_name", None) or "unresolved"
        method = getattr(request, "method", "")
        method = method if method in {"GET", "POST", "HEAD", "OPTIONS"} else "OTHER"
        status = getattr(record, "status_code", 0)
        status = status if isinstance(status, int) else 0
        error = record.exc_info[0] if record.exc_info else None
        error_name = error.__name__ if isinstance(error, type) else "none"
        return f"{record.levelname} status={status} method={method} route={route} error={error_name}"
