import os
from celery import Celery


#Đặt biến môi trường cho Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_kav.settings')

app = Celery('django_kav')

# Load cấu hình từ Django settings
app.config_from_object('django.conf:settings', namespace='CELERY')

# Tự động tìm và đăng ký các task từ các app
app.autodiscover_tasks(['tasks'])
