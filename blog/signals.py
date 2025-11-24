from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import (
    Comment,
    Notification,
    Follow
)

@receiver(post_save, sender=Comment)
def create_notification(sender, instance, created, **kwargs):
    if created:
        message = f'{instance.user} commented on ({instance.post}) post.'
        Notification.objects.create(message=message, user=instance.post.user)

@receiver(post_save, sender=Follow)
def create_notification(sender, instance, created, **kwargs):
    if created:
        message = f'{instance.follower} start following {instance.following}'
        Notification.objects.create(message=message, user=instance.following)