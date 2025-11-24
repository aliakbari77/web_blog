from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, logout as auth_logout, login as auth_login
from django.http import HttpResponse
from django.contrib.auth.models import User

from account.forms import UserRegisterForm

from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView

from account.models import Profile
from .serializers import UserSerializer

class RegisterUser(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UpdateUser(RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

