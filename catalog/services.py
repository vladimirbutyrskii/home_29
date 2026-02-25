from django.core.cache import cache

from catalog.models import Product, Category
from config.settings import CACHE_ENABLED


def get_products_from_cache():
    if not CACHE_ENABLED:
        return Product.objects.all()
    key = "product_list"
    products = cache.get(key)
    if products is not None:
        return products
    products = Product.objects.all()
    cache.set(key, products)
    return products


def get_products_by_category(category_id: int):    #-> List[Product]:
    """
    Упрощенная версия - возвращает список продуктов без QuerySet
    """
    try:
        category = Category.objects.get(id=category_id)
        return list(Product.objects.filter(
            category=category,
            is_published=True
        ).order_by('name'))
    except Category.DoesNotExist:
        return []



