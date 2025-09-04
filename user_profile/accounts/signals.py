# accounts/signals.py
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Profile

User = get_user_model()

@receiver(post_save, sender=User)
def create_profile_for_new_user(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_delete, sender=Profile)
def delete_avatar_file_on_profile_delete(sender, instance, **kwargs):
    # If there is an avatar file on storage, delete it when Profile is deleted
    if instance.avatar:
        instance.avatar.delete(save=False)
