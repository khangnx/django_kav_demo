from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from rest_framework_simplejwt.tokens import RefreshToken
from .forms import LoginForm
from services.post_rabit_mq import send_to_queue


def user_register(request):
    print("Suser_register called")
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')

        # Kiểm tra username đã tồn tại
        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html', {
                'error': 'Tên đăng nhập đã tồn tại'
            })

        # Tạo user mới
        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password),
            first_name=first_name,
            last_name=last_name
        )

        # Gửi thông tin lên RabbitMQ
        send_to_queue({
            'email': email,
            'subject': 'Welcome to DjangoKav',
            'body': f'Xin chào {username}, cảm ơn bạn đã đăng ký!'
        })

        # Sau khi đăng ký thành công, chuyển hướng đến trang đăng nhập
        return redirect('login')

    return render(request, 'accounts/register.html')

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