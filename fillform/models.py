from django.db import models

class Registerform(models.Model):
    fname= models.CharField(max_length=50)
    lname= models.CharField(max_length=50)
    email= models.CharField(max_length=100)
# Create your models here.
