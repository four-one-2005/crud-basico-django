from django.shortcuts import render, redirect
from django.contrib import messages
from bson import ObjectId
from bson.errors import InvalidId
from datetime import datetime
from core.db import get_db
from .forms import CommentForm


def _fix_id(doc):
    if doc and '_id' in doc:
        doc['id'] = str(doc['_id'])
        del doc['_id']
    return doc


def comment_list(request):
    db = get_db()
    query = request.GET.get('q', '')
    page = int(request.GET.get('page', 1))
    per_page = 20
    skip = (page - 1) * per_page

    filter_query = {}
    if query:
        filter_query = {'name': {'$regex': query, '$options': 'i'}}

    total = db.comments.count_documents(filter_query)
    comments = list(db.comments.find(filter_query).sort('date', -1).skip(skip).limit(per_page))
    for c in comments:
        c['id'] = str(c['_id'])
        c['movie_id'] = str(c.get('movie_id', ''))
        del c['_id']

    total_pages = (total + per_page - 1) // per_page
    return render(request, 'comments/list.html', {
        'comments': comments, 'query': query,
        'page': page, 'total_pages': total_pages, 'total': total,
    })


def comment_create(request):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            doc = {
                'name': data['name'],
                'email': data['email'],
                'text': data['text'],
                'date': datetime.utcnow(),
            }
            if data.get('movie_id'):
                try:
                    doc['movie_id'] = ObjectId(data['movie_id'])
                except Exception:
                    pass
            db = get_db()
            db.comments.insert_one(doc)
            messages.success(request, '✅ Comentario creado exitosamente.')
            return redirect('comment_list')
    else:
        form = CommentForm()
    return render(request, 'comments/form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Comentario'})


def comment_edit(request, comment_id):
    db = get_db()
    try:
        comment = db.comments.find_one({'_id': ObjectId(comment_id)})
    except InvalidId:
        return redirect('comment_list')
    if not comment:
        messages.error(request, 'Comentario no encontrado.')
        return redirect('comment_list')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            update = {'name': data['name'], 'email': data['email'], 'text': data['text']}
            db.comments.update_one({'_id': ObjectId(comment_id)}, {'$set': update})
            messages.success(request, '✅ Comentario actualizado.')
            return redirect('comment_list')
    else:
        initial = {
            'name': comment.get('name', ''),
            'email': comment.get('email', ''),
            'text': comment.get('text', ''),
            'movie_id': str(comment.get('movie_id', '')),
        }
        form = CommentForm(initial=initial)

    comment = _fix_id(comment)
    return render(request, 'comments/form.html', {
        'form': form, 'action': 'Actualizar', 'title': 'Editar Comentario', 'comment': comment
    })


def comment_delete(request, comment_id):
    db = get_db()
    try:
        comment = db.comments.find_one({'_id': ObjectId(comment_id)}, {'name': 1})
    except InvalidId:
        return redirect('comment_list')
    if request.method == 'POST':
        db.comments.delete_one({'_id': ObjectId(comment_id)})
        messages.success(request, '🗑️ Comentario eliminado.')
        return redirect('comment_list')
    comment = _fix_id(comment)
    return render(request, 'confirm_delete.html', {
        'object_name': f'comentario de {comment.get("name", "")}',
        'cancel_url': '/comments/',
    })
