from django.db import models
from core.models import AbstractBaseModel
from schools.models import School
from chats.models import ChatSession

class Plan(AbstractBaseModel):
    name = models.CharField(max_length=100, unique=True)
    max_students = models.IntegerField(help_text="-1 for unlimited")
    max_agents = models.IntegerField(help_text="-1 for unlimited")
    price_monthly = models.DecimalField(max_digits=10, decimal_places=2)
    token_limit = models.IntegerField(default=10000, help_text="-1 for unlimited")

    def __str__(self):
        return self.name

class Subscription(AbstractBaseModel):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('past_due', 'Past Due'),
        ('canceled', 'Canceled'),
    )

    school = models.OneToOneField(School, on_delete=models.CASCADE, related_name='subscription')
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT, related_name='subscriptions')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    tokens_used_this_month = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.school.name} - {self.plan.name}"

class TokenUsageLog(AbstractBaseModel):
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='token_logs')
    session = models.ForeignKey(ChatSession, on_delete=models.SET_NULL, null=True, blank=True)
    tokens_used = models.IntegerField()

    def __str__(self):
        return f"{self.school.name} - {self.tokens_used} tokens at {self.created_at.strftime('%Y-%m-%d %H:%M')}"
