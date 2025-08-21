from django.db import models


# Create your models here.

class category(models.Model):
    category_name = models.CharField(max_length=50)
    category_image= models.ImageField(upload_to='category_images/')
   
    def __str__(self):
        return self.category_name
    
class activities(models.Model):
    title = models.CharField(max_length=50)
    description= models.TextField(max_length=400)
    posted_on= models.DateTimeField()
    contact_no= models.BigIntegerField()
    email= models.EmailField(max_length=20)
   
    def __str__(self):
        return self.title