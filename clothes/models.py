from django.db import models
from decimal import Decimal


class Clothing(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='clothing_images/', null=True, blank=True)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    discount = models.PositiveIntegerField()


    def __str__(self):
        return self.name 
    
    def get_discounted_price(self):
        if self.discount > 0:
            discounted_price = self.price * (Decimal(100 - self.discount) / Decimal(100))
            return discounted_price
        return self.price
    


    