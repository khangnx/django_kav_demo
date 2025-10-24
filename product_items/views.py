from django.shortcuts import render, get_object_or_404, redirect
from .models import ProductItem
from .forms import ProductItemForm

def product_items_list(request):
    items = ProductItem.objects.select_related('product').all()
    return render(request, 'product_items/product_items_list.html', {'items': items})

def product_item_create(request):
    form = ProductItemForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('product_items_list')
    return render(request, 'product_items/product_items_form.html', {'form': form, 'action': 'Tạo mới'})

def product_item_update(request, pk):
    item = get_object_or_404(ProductItem, pk=pk)
    form = ProductItemForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('product_items_list')
    return render(request, 'product_items/product_items_form.html', {'form': form, 'action': 'Cập nhật'})

def product_item_delete(request, pk):
    item = get_object_or_404(ProductItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('product_items_list')
    return render(request, 'product_items/product_items_confirm_delete.html', {'item': item})