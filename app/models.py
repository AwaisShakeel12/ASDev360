from django.db import models

# Create your models here.

class Project(models.Model):
    category = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    about = models.CharField(max_length=200)
    link =  models.CharField(default=1,max_length=500)
    image = models.ImageField(upload_to='projects/')


    
   