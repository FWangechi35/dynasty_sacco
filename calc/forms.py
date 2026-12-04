from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Profile


class RegisterForm(forms.Form):
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)


    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError("An account with this email already exists")
        return email

    def clean_phone(self):
        phone = self.cleaned_data['phone'].replace(' ','')
        if not phone.lstrip('+').isdigit() or len(phone)< 10:
            raise forms.ValidationError("Enter a valid Phone Nember.")
        return phone

    def clean(self):
        cleaned = super().clean()
        p1, p2 = cleaned.get('password1'), cleaned.get('password2')
        if p1 and p2:
            if p1 != p2:
                self.add_error('password2', "Passwords do not match.")
            else:
                validate_password(p1)
        return cleaned

    def save(self):
        data = self.cleaned_data
        first, _, last = data['full_name'].strip().partition(' ')
        user = User.objects.create_user(
            username=data['email'],
            email=data['email'],
            password=data['password1'],
            first_name=first,
            last_name=last,
        )
        Profile.objects.create(user=user, phone=data['phone'])
        return user