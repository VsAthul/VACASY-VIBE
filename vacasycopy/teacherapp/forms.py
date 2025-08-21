from django import forms
from .models import teacher, TeacherFee, TeacherLocation

class TeacherProfileForm(forms.ModelForm):
    class Meta:
        model = teacher
        fields = ['name', 'photo', 'phone_number', 'qualification', 'certificate', 'description', 'category']

class TeacherFeeForm(forms.ModelForm):
    class Meta:
        model = TeacherFee
        fields = ['fee']

class TeacherLocationForm(forms.ModelForm):
    class Meta:
        model = TeacherLocation
        fields = ['latitude', 'longitude']
