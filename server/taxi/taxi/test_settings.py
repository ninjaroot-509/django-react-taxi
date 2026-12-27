import tempfile
from .settings import *

SECRET_KEY = "only-for-local-tests-never-for-production"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
CHANNEL_LAYERS = {"default": {"BACKEND": "channels.layers.InMemoryChannelLayer"}}
MEDIA_ROOT = tempfile.mkdtemp()
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
