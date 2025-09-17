from django.db import models

# Create your models here.
from django.db import models
 
# Create your models here.
class Category(models.Model):
    id = models.AutoField(primary_key=True)   # Explicit primary key (optional, Django adds it automatically)
    name = models.CharField(max_length=100, unique=True)
 
    def __str__(self):
        return self.name
 
 
class Product(models.Model):
    id = models.AutoField(primary_key=True)   # Explicit primary key
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
   
    # Foreign key to Category
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,  # what happens when a Category is deleted
        related_name='products'    # allows reverse access: category.products.all()
    )
 
    def __str__(self):
        return f"{self.name} ({self.category.name})"
 
