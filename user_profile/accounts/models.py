from django.db import models

# Create your models here.
# accounts/models.py
from django.conf import settings
from django.db import models

def user_avatar_path(instance, filename):
    """
    Store uploads like:
      media/avatars/user_<id>/<filename>
    """
    return f"avatars/user_{instance.user_id}/{filename}"

class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    bio = models.TextField(blank=True)
    avatar = models.ImageField(
        upload_to=user_avatar_path,
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"Profile({self.user})"
