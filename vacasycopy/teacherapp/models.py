from django.db import models
from homeapp.models import*
from parentapp.models import*

# Create your models here.
class days(models.Model):
    dayname=models.CharField(max_length=100)
class batch(models.Model):
    teacher = models.ForeignKey('homeapp.teacher',on_delete=models.CASCADE)
    batchname = models.CharField(max_length=100)
class batchschedule(models.Model):
    batch=models.ForeignKey('batch',on_delete=models.CASCADE)
    day=models.ForeignKey('days',on_delete=models.CASCADE)
    timefrom=models.TimeField()
    timeto=models.TimeField() 
class TeacherFee(models.Model):
    teacher = models.ForeignKey('homeapp.teacher', on_delete=models.CASCADE)
    fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  # Default to 0

    def __str__(self):
        return f"{self.teacher.name} - {self.fee}"

class TeacherLocation(models.Model):
    teacher = models.ForeignKey('homeapp.teacher', on_delete=models.CASCADE)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, default=0.0)  # Default latitude
    longitude = models.DecimalField(max_digits=9, decimal_places=6, default=0.0)  # Default longitude

    def __str__(self):
        return f"{self.teacher.name} (Lat: {self.latitude}, Lon: {self.longitude})"

from datetime import date
class progress(models.Model):
    batch=models.ForeignKey('batch',on_delete=models.CASCADE)
    child=models.ForeignKey('parentapp.child',on_delete=models.CASCADE)
    date=models.DateField(default=date.today)
    details=models.CharField(max_length=500)
    score=models.IntegerField(default=0)


class shedule(models.Model):
    batch=models.ForeignKey('batch',on_delete=models.CASCADE)
    links=models.CharField(max_length=200)
    date=models.DateField()
    
  
