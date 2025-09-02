from django.shortcuts import render
from .models import Product
from django.core.paginator import Paginator
from django.db.models import Q

def product_list(request):
    products = Product.objects.all()

    # GET parameters
    q = request.GET.get('q', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    availability = request.GET.get('availability', '')

    # Search filter
    if q:
        products = products.filter(Q(name__icontains=q) | Q(brand__icontains=q))

    # Price filters
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Availability filter
    if availability == 'available':
        products = products.filter(is_available=True)
    elif availability == 'not_available':
        products = products.filter(is_available=False)

    # Pagination (10 per page)
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'q': q,
        'min_price': min_price,
        'max_price': max_price,
        'availability': availability,
        'total_results': products.count(),
    }
    return render(request, 'products/product_list.html', context)
