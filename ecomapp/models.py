from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.FloatField()
    image = models.URLField(max_length=200, blank=True)
    stock = models.IntegerField()
    category = models.CharField(max_length=200)
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.FloatField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def save (self, *args,**kwargs):
        self.total_price = self.product.price * self.quantity
        super().save(*args,**kwargs)
        
    