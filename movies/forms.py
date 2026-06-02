from django import forms

GENRES_CHOICES = [
    ('Action', 'Action'), ('Adventure', 'Adventure'), ('Animation', 'Animation'),
    ('Comedy', 'Comedy'), ('Crime', 'Crime'), ('Documentary', 'Documentary'),
    ('Drama', 'Drama'), ('Fantasy', 'Fantasy'), ('History', 'History'),
    ('Horror', 'Horror'), ('Music', 'Music'), ('Mystery', 'Mystery'),
    ('Romance', 'Romance'), ('Sci-Fi', 'Sci-Fi'), ('Short', 'Short'),
    ('Sport', 'Sport'), ('Thriller', 'Thriller'), ('War', 'War'), ('Western', 'Western'),
]

RATED_CHOICES = [
    ('', 'Sin clasificar'), ('G', 'G'), ('PG', 'PG'), ('PG-13', 'PG-13'),
    ('R', 'R'), ('NC-17', 'NC-17'), ('TV-MA', 'TV-MA'), ('NOT RATED', 'NOT RATED'),
]

class MovieForm(forms.Form):
    title = forms.CharField(
        max_length=300,
        label='Título',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título de la película'})
    )
    year = forms.IntegerField(
        label='Año',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2024'})
    )
    plot = forms.CharField(
        label='Sinopsis',
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción de la película...'})
    )
    genres = forms.CharField(
        label='Géneros (separados por coma)',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Drama, Action, Comedy'})
    )
    rated = forms.ChoiceField(
        choices=RATED_CHOICES,
        label='Clasificación',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    runtime = forms.IntegerField(
        label='Duración (min)',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '120'})
    )
    directors = forms.CharField(
        label='Directores (separados por coma)',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Director 1, Director 2'})
    )
    poster = forms.URLField(
        label='URL del Póster',
        required=False,
        widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'})
    )
