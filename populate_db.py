import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coore.settings')
django.setup()

from django.conf import settings
from store.models import Category, Product
from PIL import Image

def populate():
    # Clear existing data
    Product.objects.all().delete()
    Category.objects.all().delete()

    # Create Categories
    dresses = Category.objects.create(name='Dresses')
    tops = Category.objects.create(name='Tops')
    bottoms = Category.objects.create(name='Bottoms')

    # Helper to create dummy images
    def create_image(filename, color, name):
        directory = os.path.join(settings.MEDIA_ROOT, 'products')
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, filename)
        
        # Create a new image with a solid color
        img = Image.new('RGB', (600, 800), color=color)
        # Save it
        img.save(path)
        return f'products/{filename}'

    # Create Products
    Product.objects.create(
        category=dresses,
        name='Floral Summer Dress',
        description='A beautiful light dress for sunny days.',
        price=49.99,
        image=create_image('dress.jpg', '#e74c3c', 'Dress')
    )
    
    Product.objects.create(
        category=tops,
        name='Classic White Tee',
        description='Essential cotton t-shirt.',
        price=19.99,
        image=create_image('shirt.jpg', '#3498db', 'Tee')
    )
    
    Product.objects.create(
        category=bottoms,
        name='High-Waist Jeans',
        description='Vintage style denim.',
        price=59.99,
        image=create_image('jeans.jpg', '#2c3e50', 'Jeans')
    )

    print("Database populated with sample data and images!")

if __name__ == '__main__':
    populate()
