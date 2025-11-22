from django.db import models

# Create your models here.
class Games(models.Model):
    category=models.CharField(max_length=100)
    subcategory=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    size_in_gb=models.PositiveIntegerField()
    
    def __str__(self):
        return self.name