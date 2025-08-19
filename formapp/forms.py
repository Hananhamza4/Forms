from django import forms
from .models import Contact,Login

class Contactform(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name","email","message"]
class Loginform(forms.ModelForm):
    class   Meta:
        model = Login
        fields = ["email","password"]