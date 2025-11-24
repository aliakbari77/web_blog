from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterUser.as_view(), name='register_user'),
    path('update/<int:pk>/', views.UpdateUser.as_view(), name='update_user'),
]