
# accounts/apps.py
import os
from django.apps import AppConfig
from django.conf import settings

class AccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "accounts"

    def ready(self):
        # Import signals so receivers are registered
        from . import signals  # noqa: F401

        # Ensure base avatars folder exists; harmless if it already does
        os.makedirs(os.path.join(settings.MEDIA_ROOT, "avatars"), exist_ok=True)
