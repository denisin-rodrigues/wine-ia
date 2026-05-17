from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('register/school/', views.SchoolRegisterView.as_view(), name='register_school'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
]
