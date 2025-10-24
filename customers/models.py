from django.db import models
from django.db.models import Q

class Customer(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'customer'  # Tên bảng tùy chỉnh
        ordering = ['-created_at']  # Mặc định sắp xếp theo ngày tạo mới nhất
        verbose_name = 'Khách hàng'
        verbose_name_plural = 'Danh sách khách hàng'
        unique_together = ('full_name', 'phone')  # Không cho trùng tên + số điện thoại
        indexes = [
            models.Index(fields=['email'], name='email_idx'),
            models.Index(fields=['is_active', 'created_at']),
        ]
        permissions = [
            ("can_export_customers", "Can export customer list"),
        ]