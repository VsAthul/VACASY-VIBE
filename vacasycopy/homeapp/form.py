from django import forms
from .models import*  # Import the correct model
import re


class loginForms(forms.ModelForm):
    class Meta:
        model = login
        fields = ['email', 'password']
        
        widgets = {
            'email': forms.EmailInput(attrs={  # Use TextInput for styling
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),
            'password': forms.PasswordInput(attrs={  # Use PasswordInput for hidden text
                'class': 'form-control',
                'placeholder': 'Enter your password'
            }),
        }


class TeacherRegForm(forms.ModelForm):

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
            
        }),
        label="Confirm Password"
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your Email'
        }),
        label="Email"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        }),
        label="Password"
    )

    class Meta:
        model = teacher  # Use the correct model
        fields = ['name', 'phone_number', 'qualification','photo','description','category','certificate']

    def _init_(self, *args, **kwargs):
        super()._init_(*args, **kwargs)
        self.fields['category_id'].empty_label = "Select Category"
        
        widgets = {
            'name': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Name'
            }),
            'phone_number': forms.NumberInput(attrs={
            'type': 'tel',
            'class': 'form-control',
            'placeholder': 'Phone Number'
            }),
            'category': forms.ChoiceField(attrs={
            'class': 'form-control',
            
            }),
            'certicate': forms.FileInput(attrs={
            'class': 'form-control',
            
            }),
            'qualification': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Qualification'
            }),
            'photo': forms.FileInput(attrs={
            'class': 'form-control',
            'placeholder': 'Image'
            }),
            'description': forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Description',
            'style': 'height: 100px'
            }),
        }


    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not re.match(r'^[A-Za-z\s]+$', name):  # Allow only letters and spaces
            raise forms.ValidationError("Name must contain only letters and spaces.")
        return name

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if not phone_number or len(str(phone_number)) != 10:  # Must have exactly 10 digits
            raise forms.ValidationError("Phone number must be exactly 10 digits.")
        return phone_number

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match")

        return cleaned_data
    

class ParentRegForm(forms.ModelForm):

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
            
        }),
        label="Confirm Password"
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your Email'
        }),
        label="Email"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        }),
        label="Password"
    )

    class Meta:
        model =  parent # Use the correct model
        fields = ['name', 'phone_number', 'occupation','city','district_id']

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['district_id'].empty_label ="select district"
        widgets = {
            'name': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Name'
            }),
            'phone_number': forms.NumberInput(attrs={
            'type': 'tel',
            'class': 'form-control',
            'placeholder': 'Phone Number'
            }),
            'occupation': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'occupation'
            }),
            'city': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'city'
            }),
            
        }
