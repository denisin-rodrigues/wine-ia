from django.db import models
from django.contrib.auth import get_user_model
from core.models import AbstractBaseModel
from agents.models import Agent

User = get_user_model()

class ChatSession(AbstractBaseModel):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='chat_sessions')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sessions')
    current_model = models.CharField(max_length=50, default='gpt-5-mini')
    title = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Chat with {self.agent.name} - {self.student.get_short_name()}"

class Message(AbstractBaseModel):
    ROLE_CHOICES = (
        ('user', 'User'),
        ('assistant', 'Assistant'),
    )

    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    content = models.TextField()
    model_used = models.CharField(max_length=50, blank=True)
    tokens_input = models.IntegerField(default=0)
    tokens_output = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.role.capitalize()} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"

class MessageFeedback(AbstractBaseModel):
    message = models.OneToOneField(Message, on_delete=models.CASCADE, related_name='feedback')
    is_positive = models.BooleanField()
    comment = models.TextField(blank=True)

    def __str__(self):
        return f"Feedback for {self.message.id} - {'Positive' if self.is_positive else 'Negative'}"
