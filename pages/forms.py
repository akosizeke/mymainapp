# pages/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

# Kunin ang built-in User model
User = get_user_model() 

class CustomUserCreationForm(UserCreationForm):
    # Magdagdag ng mga bagong field
    first_name = forms.CharField(label='First Name', max_length=30, required=True)
    last_name = forms.CharField(label='Last Name', max_length=150, required=True)
    email = forms.EmailField(label='Email Address', max_length=254, required=True) 

    class Meta:
        model = User
        # Isama ang username, password, at ang mga bagong fields
        # Tiyakin na ang password fields ay nasa huli
        fields = ('username', 'email', 'first_name', 'last_name') + UserCreationForm.Meta.fields[2:]

    # I-o-override natin ang save method para siguradong mai-save ang first_name, last_name, at email
    def save(self, commit=True):
        # I-save muna ang User object mula sa parent form (UserCreationForm)
        user = super().save(commit=False)
        
        # Manu-mano nating i-set ang values ng mga bagong fields sa User object
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        
        if commit:
            user.save()
        return user