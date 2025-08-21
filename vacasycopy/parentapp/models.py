from django.db import models
from homeapp.models import*
from adminapp.models import*
from datetime import date
from teacherapp.models import*
# Create your models here.


class child(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    dob = models.DateField()
    photo = models.ImageField(upload_to='child_image/')  # Changed to 'child_image/' for clarity
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)  # Gender as a choice field
    hobbies = models.TextField(blank=True, null=True)  # Hobbies as a text field (optional)
    parent_id = models.ForeignKey('homeapp.parent', on_delete=models.CASCADE)  # Relationship with parent

    def __str__(self):
        return self.name

class  entrolment(models.Model):
    child=models.ForeignKey('child',on_delete=models.CASCADE)
    category=models.ForeignKey('adminapp.category',on_delete=models.CASCADE)
    joiningdate=models.DateField(default=date.today)
    status=models.CharField(max_length=100,default="active")
    batch_id=models.ForeignKey('teacherapp.batch',on_delete=models.CASCADE)
    certificate_issued = models.BooleanField(default=False) 

class adminpayment(models.Model):
    date=models.DateField(default=date.today)
    entrolment=models.ForeignKey('entrolment',on_delete=models.CASCADE)

class payment(models.Model):
    date=models.DateField(default=date.today)
    amount=models.IntegerField()
    entrolment=models.ForeignKey('entrolment',on_delete=models.CASCADE)
    
class childlogin(models.Model):
     child=models.ForeignKey('child',on_delete=models.CASCADE)
     login_id = models.ForeignKey('homeapp.login', on_delete=models.CASCADE)
from django.utils import timezone

class TeacherReview(models.Model):
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    teacher = models.ForeignKey('homeapp.teacher', on_delete=models.CASCADE)
    parent = models.ForeignKey('homeapp.parent', on_delete=models.CASCADE)
    child = models.ForeignKey('parentapp.child', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES)
    review = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        unique_together = ('teacher', 'parent', 'child')  # One review per parent per teacher per child
    
    def __str__(self):
        return f"{self.rating} stars by {self.parent.name} for {self.teacher.name}"