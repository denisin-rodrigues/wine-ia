from django.urls import path, include
from . import views

app_name = 'schools'

urlpatterns = [
    path('dashboard/', views.SchoolDashboardView.as_view(), name='dashboard'),
    path('courses/', include('courses.urls')),
    path('agents/', include('agents.urls')),
    path('students/', views.StudentListView.as_view(), name='student_list'),
    path('students/enroll/', views.EnrollStudentView.as_view(), name='student_enroll'),
    path('students/<uuid:pk>/unenroll/', views.UnenrollStudentView.as_view(), name='student_unenroll'),
]
