from django import forms

class TheaterForm(forms.Form):
    theater_id = forms.IntegerField(
        label='Theater ID',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Número de teatro'})
    )
    street1 = forms.CharField(
        max_length=300, label='Dirección (Calle)',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '340 W Market'})
    )
    city = forms.CharField(
        max_length=100, label='Ciudad',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bloomington'})
    )
    state = forms.CharField(
        max_length=100, label='Estado',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'MN'})
    )
    zipcode = forms.CharField(
        max_length=20, label='Código Postal', required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '55425'})
    )
    longitude = forms.FloatField(
        label='Longitud', required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '-93.24565', 'step': 'any'})
    )
    latitude = forms.FloatField(
        label='Latitud', required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '44.85466', 'step': 'any'})
    )
