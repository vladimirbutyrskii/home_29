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


#  -----------------------------------------------------------

# def get_products_by_category(category_id: int) -> QuerySet[Product]:

    # # Проверяем существование категории
    # category = Category.objects.get(id=category_id)
    #
    # # Возвращаем все активные продукты в категории
    # return Product.objects.filter(
    #     category=category,
    #     is_active=True
    # ).select_related('category').order_by('-created_at')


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


# def get_category_info(category_id: int) -> Optional[Category]:
#     """
#     Возвращает информацию о категории по ID
#     """
#     try:
#         return Category.objects.get(id=category_id, is_active=True)
#     except Category.DoesNotExist:
#         return None


# def get_products_count_in_category(category_id: int) -> int:
#     """
#     Возвращает количество продуктов в категории
#     """
#     try:
#         category = Category.objects.get(id=category_id, is_active=True)
#         return category.products.filter(is_active=True).count()
#     except Category.DoesNotExist:
#         return 0
