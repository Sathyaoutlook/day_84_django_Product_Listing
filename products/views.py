from django.shortcuts import render
from .models import Product
from .forms import ProductSearchForm
from django.db.models import Q
from django.core.paginator import Paginator

def product_list(request):
    form = ProductSearchForm(request.GET)
    products = Product.objects.all()

    if form.is_valid():
        query = form.cleaned_data.get('query')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')
        is_available = form.cleaned_data.get('is_available')

        if query:
            products = products.filter(
                Q(name__icontains=query) | Q(brand__icontains=query)
            )
        if min_price is not None:
            products = products.filter(price__gte=min_price)
        if max_price is not None:
            products = products.filter(price__lte=max_price)
        if is_available in ('1', '0'):
            products = products.filter(is_available=bool(int(is_available)))

    paginator = Paginator(products, 10)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    context = {
        'form': form,
        'page_obj': page_obj,
        'total_results': products.count(),
    }
    return render(request, 'products/product_list.html', context)
