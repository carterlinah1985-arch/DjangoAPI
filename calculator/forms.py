from django import forms
from .models import Calculate
 
class userForm(forms.ModelForm):  
 
    class Meta:
        model= Calculate
        fields=['num1', 'num2']