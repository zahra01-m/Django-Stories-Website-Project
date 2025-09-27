from.models import readers
from django import forms

class ReaderForm(forms.ModelForm):
    
    class Meta:
        model = readers
        fields = ("user_name","email","password","againpassword",)

        labels={
            "user_name":"Your Name",
            "email":"Your Email",
            "password":"Your Password",
            "againpassword":"confirm Your Password"

        }
        widgets={
            'password':forms.PasswordInput(),
            'againpassword':forms.PasswordInput(),
        }
