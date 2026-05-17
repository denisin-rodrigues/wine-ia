from django.urls import path
from . import views

app_name = 'platform'

urlpatterns = [
    path('dashboard/', views.PlatformDashboardView.as_view(), name='dashboard'),
]
