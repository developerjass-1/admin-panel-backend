from django.urls import path
from .views.login_view import LoginView
from .views.protected_view import ProtectedView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('protected/', ProtectedView.as_view(), name='protected'),
]
