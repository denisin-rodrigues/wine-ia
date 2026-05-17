from django.urls import path
from . import views

app_name = 'web'

urlpatterns = [
    path('', views.LandingPageView.as_view(), name='landing'),
    path('pricing/', views.PricingView.as_view(), name='pricing'),
    path('terms/', views.TermsView.as_view(), name='terms'),
    path('privacy/', views.PrivacyPolicyView.as_view(), name='privacy'),
]
