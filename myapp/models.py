from django.db import models
 
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_images/')
 
    def __str__(self):
        return self.name
 
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    overview = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    duration = models.CharField(max_length=50, default="1 Month")
    level = models.CharField(max_length=50, default="Beginner to Advance")
    certification = models.CharField(max_length=50, default="Yes")
    mode = models.CharField(max_length=100, default="Online & Offline")
    job_offer = models.BooleanField(default=False)
    image = models.ImageField(upload_to='product_images/')
    is_active = models.BooleanField(default=True)
 
    def __str__(self):
        return self.name