from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('checkout/mock/pro/', views.CheckoutMockView.as_view(), name='checkout_mock_pro'),
]
