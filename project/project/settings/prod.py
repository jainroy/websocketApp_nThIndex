# project/settings/prod.py
from .base import *

DEBUG = False

# Set your actual domain or IP
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# # Example: configure production database (PostgreSQL/MySQL/etc)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',  # or mysql, etc.
#         'NAME': config('PROD_DB_NAME'),
#         'USER': config('PROD_DB_USER'),
#         'PASSWORD': config('PROD_DB_PASSWORD'),
#         'HOST': config('PROD_DB_HOST', default='localhost'),
#         'PORT': config('PROD_DB_PORT', default='5432'),
#     }
# }

# Add security settings for prod
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Add any other production security settings here
