from django.shortcuts import render, redirect
from django.contrib import messages
from bson import ObjectId
from bson.errors import InvalidId
from core.db import get_db
from .forms import UserForm


def _fix_id(doc):
    if doc and '_id' in doc:
        doc['id'] = str(doc['_id'])
        del doc['_id']
    return doc


def user_list(request):
    db = get_db()
    query = request.GET.get('q', '')
    page = int(request.GET.get('page', 1))
    per_page = 20
    skip = (page - 1) * per_page

    filter_query = {}
    if query:
        filter_query = {'$or': [
            {'name': {'$regex': query, '$options': 'i'}},
            {'email': {'$regex': query, '$options': 'i'}},
        ]}

    total = db.users.count_documents(filter_query)
    users = list(db.users.find(filter_query, {'name': 1, 'email': 1}).skip(skip).limit(per_page))
    users = [_fix_id(u) for u in users]

    total_pages = (total + per_page - 1) // per_page
    return render(request, 'users/list.html', {
        'users': users, 'query': query,
        'page': page, 'total_pages': total_pages, 'total': total,
    })


def user_create(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            db = get_db()
            if db.users.find_one({'email': data['email']}):
                messages.error(request, '⚠️ Ya existe un usuario con ese email.')
                return render(request, 'users/form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Usuario'})
            doc = {'name': data['name'], 'email': data['email']}
            if data.get('password'):
                doc['password'] = data['password']
            db.users.insert_one(doc)
            messages.success(request, f'✅ Usuario "{data["name"]}" creado exitosamente.')
            return redirect('user_list')
    else:
        form = UserForm()
    return render(request, 'users/form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Usuario'})


def user_edit(request, user_id):
    db = get_db()
    try:
        user = db.users.find_one({'_id': ObjectId(user_id)})
    except InvalidId:
        return redirect('user_list')
    if not user:
        messages.error(request, 'Usuario no encontrado.')
        return redirect('user_list')

    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            update = {'name': data['name'], 'email': data['email']}
            if data.get('password'):
                update['password'] = data['password']
            db.users.update_one({'_id': ObjectId(user_id)}, {'$set': update})
            messages.success(request, '✅ Usuario actualizado.')
            return redirect('user_list')
    else:
        initial = {'name': user.get('name', ''), 'email': user.get('email', '')}
        form = UserForm(initial=initial)

    user = _fix_id(user)
    return render(request, 'users/form.html', {
        'form': form, 'action': 'Actualizar', 'title': f'Editar: {user["name"]}', 'user': user
    })


def user_delete(request, user_id):
    db = get_db()
    try:
        user = db.users.find_one({'_id': ObjectId(user_id)}, {'name': 1})
    except InvalidId:
        return redirect('user_list')
    if request.method == 'POST':
        db.users.delete_one({'_id': ObjectId(user_id)})
        messages.success(request, '🗑️ Usuario eliminado.')
        return redirect('user_list')
    user = _fix_id(user)
    return render(request, 'confirm_delete.html', {
        'object_name': user.get('name', 'este usuario'),
        'cancel_url': '/users/',
    })
