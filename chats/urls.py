from django.urls import path
from . import views

app_name = 'chats'

urlpatterns = [
    path('dashboard/', views.StudentDashboardView.as_view(), name='dashboard'),
    path('session/create/<uuid:agent_id>/', views.ChatSessionCreateView.as_view(), name='session_create'),
    path('room/<uuid:pk>/', views.ChatRoomView.as_view(), name='room'),
    path('api/send/', views.SendMessageAPI.as_view(), name='api_send'),
    path('api/feedback/', views.FeedbackAPI.as_view(), name='api_feedback'),
]
