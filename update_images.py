import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coore.settings')
django.setup()

from store.models import Product

def update_images():
    # Update Dress
    try:
        dress = Product.objects.get(name__icontains='Dress')
        dress.image = 'products/floral_dress.png'
        dress.save()
        print("Updated Dress image.")
    except Product.DoesNotExist:
        print("Dress not found.")

    # Update Tee
    try:
        tee = Product.objects.get(name__icontains='Tee')
        tee.image = 'products/white_tee.png'
        tee.save()
        print("Updated Tee image.")
    except Product.DoesNotExist:
        print("Tee not found.")

if __name__ == '__main__':
    update_images()
