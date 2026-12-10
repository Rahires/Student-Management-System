from django.db import models

# Create your models here.
class Student(models.Model):
    Name=models.CharField(max_length=200)
    Class=models.CharField(max_length=100)
    Address=models.CharField(max_length=300)
    Email=models.EmailField(max_length=100,unique=True)
    Mob=models.CharField(max_length=10,unique=True)
    
    def __str__(self):
        return self.Name
