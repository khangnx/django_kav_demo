from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .forms import LoginForm

def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(request, username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            # Lưu token vào session
            request.session['access_token'] = str(refresh.access_token)
            request.session['refresh_token'] = str(refresh)
            return redirect('home')
        else:
            return render(request, 'accounts/login.html', {'form': form, 'error': 'Sai tên đăng nhập hoặc mật khẩu'})
    return render(request, 'accounts/login.html', {'form': form})

def home_view(request):
    token = request.session.get('access_token')
    if token:
        return render(request, 'accounts/home.html', {'token': token})
    return redirect('login')