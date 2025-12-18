import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coore.settings')
django.setup()

from store.models import Product

def fix_jeans_image():
    try:
        jeans = Product.objects.get(name__icontains='Jeans')
        jeans.image = 'products/blue_jeans.jpg'
        jeans.save()
        print(f"Updated Jeans image to: {jeans.image}")
    except Product.DoesNotExist:
        print("Jeans product not found.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    fix_jeans_image()
