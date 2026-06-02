from django import forms

class CommentForm(forms.Form):
    name = forms.CharField(
        max_length=200,
        label='Nombre',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre'})
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'})
    )
    text = forms.CharField(
        label='Comentario',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Escribe tu comentario...'})
    )
    movie_id = forms.CharField(
        label='ID de Película',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ObjectId de la película'})
    )
