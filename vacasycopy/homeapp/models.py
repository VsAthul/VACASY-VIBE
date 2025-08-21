from django.db import models
from adminapp.models import category


# Create your models here.
class login(models.Model):
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=100)
    usertype = models.CharField(max_length=50)

class teacher(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='teacher_image/')
    phone_number = models.BigIntegerField()
    login_id = models.ForeignKey('login', on_delete=models.CASCADE)
    qualification=models.CharField(max_length=100)
    certificate=models.FileField(upload_to='certificate/')
    description=models.CharField(max_length=300)
    category=models.ForeignKey('adminapp.category',on_delete=models.CASCADE)
    status=models.CharField(max_length=30,default='pending')

class district(models.Model):
     name = models.CharField(max_length=100)

     def __str__(self):
         return self.name

class parent(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.BigIntegerField()
    occupation = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    login_id = models.ForeignKey('login', on_delete=models.CASCADE)
    district_id = models.ForeignKey('district', on_delete=models.CASCADE)
