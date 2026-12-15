from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.views import View

from users.models import CustomUser
from users.forms import CustomRegisterForm, CustomLoginForm

class RegisterView(View):
    def get(self, request):
        form_user = CustomRegisterForm()
        return render(request, 'register.html', {'form': form_user})

    def post(self, request):
        form_user = CustomRegisterForm(request.POST, request.FILES)
        if form_user.is_valid():
            form_user.save()
            return redirect('/login/')
        return render(request, 'register.html', {'form': form_user})

class AuthLoginView(View):
    def get(self, request):
        form_user = AuthenticationForm()
        return render(request, 'login.html', {'form': form_user})

    def post(self, request):
        form_user = CustomLoginForm(data=request.POST)
        if form_user.is_valid():
            user = form_user.get_user()
            login(request, user)
            return redirect('/profile/')
        return render(request, 'login.html', {'form': form_user})

class AuthLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('/login/')

class ProfileView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('/login/')          # ← fixed: was `return('/login/')`

        user = CustomUser.objects.get(id=request.user.id)
        return render(request, 'profile.html', {'user': user})