from django import forms
from .models import child

class ChildForm(forms.ModelForm):
    class Meta:
        model = child
        fields = ['name', 'dob', 'photo', 'gender', 'hobbies']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'gender': forms.Select(choices=child.GENDER_CHOICES),
            'hobbies': forms.Textarea(attrs={'rows': 3}),
        }
