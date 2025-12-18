from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    sizes = models.CharField(max_length=100, default="S,M,L,XL")
    colors = models.CharField(max_length=100, default="Black,White,Blue")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_size_list(self):
        return [s.strip() for s in self.sizes.split(',')]

    def get_color_list(self):
        return [c.strip() for c in self.colors.split(',')]
