
from django import forms
from .models import ProductItem
from products.models import Product

class ProductItemForm(forms.ModelForm):
    class Meta:
        model = ProductItem
        fields = ['product', 'name', 'quantity', 'note'] #product auto load from products model through foreign key at models.py
#if you want to customize product, you can override the __init__ method to filter or modify the queryset

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.filter(price__gt=160.0)  # Example: only products with price greater than 150
