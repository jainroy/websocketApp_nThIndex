# project/settings/dev.py
from .base import *

DEBUG = True

ALLOWED_HOSTS = []

# Use SQLite for local dev
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
