from django.db import models
from django.contrib.auth import get_user_model
from core.models import AbstractBaseModel

User = get_user_model()

class School(AbstractBaseModel):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
    )

    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    logo = models.ImageField(upload_to='school_logos/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    def __str__(self):
        return self.name

class SchoolAdminProfile(AbstractBaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='school_profile')
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='admins')

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.school.name}"

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

@receiver(post_save, sender=School)
def create_free_subscription(sender, instance, created, **kwargs):
    if created:
        from billing.models import Plan, Subscription
        free_plan, _ = Plan.objects.get_or_create(
            name='Free',
            defaults={
                'price_monthly': 0.00,
                'token_limit': 10000,
                'max_agents': 1,
                'max_students': 10
            }
        )
        Subscription.objects.create(
            school=instance,
            plan=free_plan,
            status='active'
        )
