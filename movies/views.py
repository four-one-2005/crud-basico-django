from django.shortcuts import render, redirect
from django.contrib import messages
from bson import ObjectId
from bson.errors import InvalidId
from core.db import get_db
from .forms import MovieForm


def _fix_id(doc):
    """Convierte _id de ObjectId a string y lo expone como 'id' para los templates."""
    if doc and '_id' in doc:
        doc['id'] = str(doc['_id'])
        del doc['_id']
    return doc


def dashboard(request):
    db = get_db()
    stats = {
        'movies': db.movies.count_documents({}),
        'comments': db.comments.count_documents({}),
        'users': db.users.count_documents({}),
        'theaters': db.theaters.count_documents({}),
        'embedded_movies': db.embedded_movies.count_documents({}),
    }
    recent_movies = list(db.movies.find({'poster': {'$regex': '^http'}}, {'title': 1, 'year': 1, 'poster': 1}).sort('year', -1).limit(6))
    recent_movies = [_fix_id(m) for m in recent_movies]
    return render(request, 'home.html', {'stats': stats, 'recent_movies': recent_movies})


def movie_list(request):
    db = get_db()
    query = request.GET.get('q', '')
    page = int(request.GET.get('page', 1))
    per_page = 20
    skip = (page - 1) * per_page

    filter_query = {}
    if query:
        filter_query = {'title': {'$regex': query, '$options': 'i'}}

    total = db.movies.count_documents(filter_query)
    movies = list(db.movies.find(filter_query, {
        'title': 1, 'year': 1, 'rated': 1, 'runtime': 1, 'genres': 1, 'poster': 1
    }).sort('year', -1).skip(skip).limit(per_page))
    movies = [_fix_id(m) for m in movies]

    total_pages = (total + per_page - 1) // per_page
    return render(request, 'movies/list.html', {
        'movies': movies,
        'query': query,
        'page': page,
        'total_pages': total_pages,
        'total': total,
    })


def movie_detail(request, movie_id):
    db = get_db()
    try:
        movie = db.movies.find_one({'_id': ObjectId(movie_id)})
    except InvalidId:
        messages.error(request, 'ID de película inválido.')
        return redirect('movie_list')
    if not movie:
        messages.error(request, 'Película no encontrada.')
        return redirect('movie_list')
    movie = _fix_id(movie)
    comments = list(db.comments.find({'movie_id': ObjectId(movie_id)}).sort('date', -1).limit(10))
    for c in comments:
        c['id'] = str(c['_id'])
        c['movie_id'] = str(c.get('movie_id', ''))
        del c['_id']
    return render(request, 'movies/detail.html', {'movie': movie, 'comments': comments})


def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            doc = {
                'title': data['title'],
                'year': data.get('year'),
                'plot': data.get('plot', ''),
                'genres': [g.strip() for g in data['genres'].split(',')] if data.get('genres') else [],
                'rated': data.get('rated', ''),
                'runtime': data.get('runtime'),
                'directors': [d.strip() for d in data['directors'].split(',')] if data.get('directors') else [],
                'poster': data.get('poster', ''),
            }
            db = get_db()
            db.movies.insert_one(doc)
            messages.success(request, f'✅ Película "{data["title"]}" creada exitosamente.')
            return redirect('movie_list')
    else:
        form = MovieForm()
    return render(request, 'movies/form.html', {'form': form, 'action': 'Crear', 'title': 'Nueva Película'})


def movie_edit(request, movie_id):
    db = get_db()
    try:
        movie = db.movies.find_one({'_id': ObjectId(movie_id)})
    except InvalidId:
        return redirect('movie_list')
    if not movie:
        messages.error(request, 'Película no encontrada.')
        return redirect('movie_list')

    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            update = {
                'title': data['title'],
                'year': data.get('year'),
                'plot': data.get('plot', ''),
                'genres': [g.strip() for g in data['genres'].split(',')] if data.get('genres') else [],
                'rated': data.get('rated', ''),
                'runtime': data.get('runtime'),
                'directors': [d.strip() for d in data['directors'].split(',')] if data.get('directors') else [],
                'poster': data.get('poster', ''),
            }
            db.movies.update_one({'_id': ObjectId(movie_id)}, {'$set': update})
            messages.success(request, f'✅ Película "{data["title"]}" actualizada.')
            return redirect('movie_detail', movie_id=movie_id)
    else:
        initial = {
            'title': movie.get('title', ''),
            'year': movie.get('year'),
            'plot': movie.get('plot', ''),
            'genres': ', '.join(movie.get('genres', [])) if isinstance(movie.get('genres'), list) else movie.get('genres', ''),
            'rated': movie.get('rated', ''),
            'runtime': movie.get('runtime'),
            'directors': ', '.join(movie.get('directors', [])) if isinstance(movie.get('directors'), list) else movie.get('directors', ''),
            'poster': movie.get('poster', ''),
        }
        form = MovieForm(initial=initial)

    movie = _fix_id(movie)
    return render(request, 'movies/form.html', {
        'form': form, 'action': 'Actualizar',
        'title': f'Editar: {movie["title"]}', 'movie': movie
    })


def movie_delete(request, movie_id):
    db = get_db()
    try:
        movie = db.movies.find_one({'_id': ObjectId(movie_id)}, {'title': 1})
    except InvalidId:
        return redirect('movie_list')
    if request.method == 'POST':
        db.movies.delete_one({'_id': ObjectId(movie_id)})
        messages.success(request, '🗑️ Película eliminada.')
        return redirect('movie_list')
    movie = _fix_id(movie)
    return render(request, 'confirm_delete.html', {
        'object_name': movie.get('title', 'esta película'),
        'cancel_url': f'/movies/{movie_id}/',
    })
