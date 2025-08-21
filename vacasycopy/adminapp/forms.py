from django import forms
from .models import*

class categoryForm(forms.ModelForm):
    class Meta:
        model = category
        fields = ['category_name', 'category_image']

class activitiesForm(forms.ModelForm):
    class Meta:
        model = activities
        fields = ['title', 'description', 'contact_no', 'email', 'posted_on']