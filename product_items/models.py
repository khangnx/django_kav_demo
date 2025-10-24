from django.db import models
from products.models import Product

class ProductItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'product_items'  # Tên bảng tùy chỉnh
        ordering = ['-created_at']  # Mặc định sắp xếp theo ngày tạo giảm dần
