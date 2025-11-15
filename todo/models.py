from django.db import models

# Create your models here.
class Contact(models.Model):
    email=models.CharField(max_length=70)
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    desc = models.CharField(max_length=500)
    
    def __str__(self):
        return self.username