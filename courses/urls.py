from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.CourseListView.as_view(), name='list'),
    path('create/', views.CourseCreateView.as_view(), name='create'),
    path('<uuid:pk>/update/', views.CourseUpdateView.as_view(), name='update'),
    path('<uuid:pk>/delete/', views.CourseDeleteView.as_view(), name='delete'),
    path('<uuid:course_id>/material/upload/', views.MaterialCreateView.as_view(), name='material_upload'),
]
