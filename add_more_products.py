import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coore.settings')
django.setup()

from store.models import Category, Product

def add_products():
    # Get or Create Categories
    tops, _ = Category.objects.get_or_create(name='Tops')
    shoes, _ = Category.objects.get_or_create(name='Shoes')
    accessories, _ = Category.objects.get_or_create(name='Accessories')
    outerwear, _ = Category.objects.get_or_create(name='Outerwear')

    # Create Products
    Product.objects.create(
        category=outerwear,
        name='Biker Leather Jacket',
        description='Premium black leather jacket with zipper details.',
        price=129.99,
        image='products/jacket.jpg'
    )
    
    Product.objects.create(
        category=shoes,
        name='White Canvas Sneakers',
        description='Comfortable everyday sneakers.',
        price=45.00,
        image='products/sneakers.jpg'
    )
    
    Product.objects.create(
        category=accessories,
        name='Straw Summer Hat',
        description='Perfect for the beach.',
        price=25.00,
        image='products/hat.jpg'
    )

    print("Added 3 new products!")

if __name__ == '__main__':
    add_products()
