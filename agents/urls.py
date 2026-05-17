from django.urls import path
from . import views

app_name = 'agents'

urlpatterns = [
    path('', views.AgentListView.as_view(), name='list'),
    path('create/', views.AgentCreateView.as_view(), name='create'),
    path('<uuid:pk>/update/', views.AgentUpdateView.as_view(), name='update'),
    path('<uuid:pk>/delete/', views.AgentDeleteView.as_view(), name='delete'),
    path('<uuid:pk>/train/', views.AgentTrainView.as_view(), name='train'),
]
