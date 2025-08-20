from django import forms


class CreateNewUser(forms.Form):
    nombre = forms.CharField(label='Nombre usuario',max_length=100)
    mensaje = forms.CharField(label='mensaje',max_length=100)
    email = forms.EmailField(label='Email usuario',max_length=100)