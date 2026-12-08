import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

from core.policy import SANDBOX_IDLE_EXPIRY

BASE_DIR = Path(__file__).resolve().parent.parent


def load_env_files(directory):
    """Load simple KEY=value files; process values win, then .env.local, then .env."""
    values = {}
    for name in (".env", ".env.local"):
        path = directory / name
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, separator, value = line.partition("=")
            if not separator or not key.strip().isidentifier():
                raise ImproperlyConfigured(f"Invalid environment entry in {name}")
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            values[key.strip()] = value
    for key, value in values.items():
        os.environ.setdefault(key, value)


load_env_files(BASE_DIR)
SECRET_KEY = os.environ.get("SECRET_KEY", "")
if not SECRET_KEY or SECRET_KEY == "replace-with-a-random-secret":
    raise ImproperlyConfigured("Set SECRET_KEY to a random value in the environment or .env.")
DEBUG = os.environ.get("DEBUG", "0") == "1"
ALLOWED_HOSTS = [host.strip() for host in os.environ.get("ALLOWED_HOSTS", "").split(",") if host.strip()]
CSRF_TRUSTED_ORIGINS = [origin.strip() for origin in os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",") if origin.strip()]
MAINTENANCE_MODE = os.environ.get("MAINTENANCE_MODE", "0") == "1"
VERSION = os.environ.get("VERSION", "development")

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.staticfiles",
    "core.apps.CoreConfig",
]
MIDDLEWARE = [
    "core.middleware.SecurityHeadersMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "core.middleware.MaintenanceMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
ROOT_URLCONF = "tablemates.urls"
WSGI_APPLICATION = "tablemates.wsgi.application"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": ["django.template.context_processors.request", "core.context.public_policy"]},
}]

database_url = os.environ.get("DATABASE_URL", "")
if os.environ.get("VERCEL") == "1" and not database_url:
    raise ImproperlyConfigured("DATABASE_URL is required on Vercel; its filesystem is not persistent.")
DATABASES = {"default": (
    dj_database_url.parse(database_url, conn_max_age=0, ssl_require=True)
    if database_url else {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
        "OPTIONS": {"transaction_mode": "IMMEDIATE", "timeout": 20},
        "TEST": {"NAME": BASE_DIR / "test_db.sqlite3"},
    }
)}
if DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql":
    # Neon's transaction pool cannot preserve cursors across transactions.
    DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True
CACHES = {"default": {
    "BACKEND": "core.cache.ExpiringDatabaseCache",
    "LOCATION": "tablemates_cache",
}}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LANGUAGE_CODE = "en"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = not DEBUG
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_AGE = int(SANDBOX_IDLE_EXPIRY.total_seconds())
SECURE_HSTS_SECONDS = 0 if DEBUG else 3600
# This short-lived demo does not opt subdomains into HSTS or request preloading.
# Expected deploy warnings W005/W021 are documented in docs/DECISIONS.md.
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
SECURE_REFERRER_POLICY = "same-origin"
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"private": {"()": "core.logging.PrivacyFormatter"}},
    "handlers": {"private": {"class": "logging.StreamHandler", "formatter": "private"}},
    "loggers": {
        "django.request": {"handlers": ["private"], "level": "ERROR", "propagate": False},
        "django.security": {"handlers": ["private"], "level": "WARNING", "propagate": False},
    },
}
