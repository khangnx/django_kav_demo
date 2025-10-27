from django.urls import path
from .views import login_view, home_view, user_register

urlpatterns = [
    path('register/', user_register, name='register'),
    path('login/', login_view, name='login'),
    path('', home_view, name='home'),
]