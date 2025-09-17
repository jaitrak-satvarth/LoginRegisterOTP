from django.urls import path
from django.contrib.auth.views import LoginView
from .views import HomePageView, RegisterPageView, UserListView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),  # shows login + register
    path('registerform/', RegisterPageView.as_view(), name='registerform'),
    path('userdetail/', UserListView.as_view(), name='userdetail'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
]
