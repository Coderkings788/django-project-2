from django.db import models

class Service(models.Model):
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    # year = models.IntegerField()

 
# Create your models here.

