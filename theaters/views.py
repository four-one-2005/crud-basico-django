from django.shortcuts import render, redirect
from django.contrib import messages
from bson import ObjectId
from bson.errors import InvalidId
from core.db import get_db
from .forms import TheaterForm


def _fix_id(doc):
    if doc and '_id' in doc:
        doc['id'] = str(doc['_id'])
        del doc['_id']
    return doc


def theater_list(request):
    db = get_db()
    query = request.GET.get('q', '')
    page = int(request.GET.get('page', 1))
    per_page = 20
    skip = (page - 1) * per_page

    filter_query = {}
    if query:
        filter_query = {'location.address.city': {'$regex': query, '$options': 'i'}}

    total = db.theaters.count_documents(filter_query)
    theaters = list(db.theaters.find(filter_query).skip(skip).limit(per_page))
    theaters = [_fix_id(t) for t in theaters]

    total_pages = (total + per_page - 1) // per_page
    return render(request, 'theaters/list.html', {
        'theaters': theaters, 'query': query,
        'page': page, 'total_pages': total_pages, 'total': total,
    })


def theater_create(request):
    if request.method == 'POST':
        form = TheaterForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            doc = {
                'theaterId': data.get('theater_id'),
                'location': {
                    'address': {
                        'street1': data['street1'],
                        'city': data['city'],
                        'state': data['state'],
                        'zipcode': data.get('zipcode', ''),
                    },
                    'geo': {
                        'type': 'Point',
                        'coordinates': [
                            data.get('longitude') or 0,
                            data.get('latitude') or 0,
                        ]
                    }
                }
            }
            db = get_db()
            db.theaters.insert_one(doc)
            messages.success(request, '✅ Teatro creado exitosamente.')
            return redirect('theater_list')
    else:
        form = TheaterForm()
    return render(request, 'theaters/form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Teatro'})


def theater_edit(request, theater_id):
    db = get_db()
    try:
        theater = db.theaters.find_one({'_id': ObjectId(theater_id)})
    except InvalidId:
        return redirect('theater_list')
    if not theater:
        messages.error(request, 'Teatro no encontrado.')
        return redirect('theater_list')

    if request.method == 'POST':
        form = TheaterForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            update = {
                'theaterId': data.get('theater_id'),
                'location.address.street1': data['street1'],
                'location.address.city': data['city'],
                'location.address.state': data['state'],
                'location.address.zipcode': data.get('zipcode', ''),
                'location.geo.coordinates': [
                    data.get('longitude') or 0,
                    data.get('latitude') or 0,
                ],
            }
            db.theaters.update_one({'_id': ObjectId(theater_id)}, {'$set': update})
            messages.success(request, '✅ Teatro actualizado.')
            return redirect('theater_list')
    else:
        loc = theater.get('location', {})
        addr = loc.get('address', {})
        coords = loc.get('geo', {}).get('coordinates', [0, 0])
        initial = {
            'theater_id': theater.get('theaterId'),
            'street1': addr.get('street1', ''),
            'city': addr.get('city', ''),
            'state': addr.get('state', ''),
            'zipcode': addr.get('zipcode', ''),
            'longitude': coords[0] if len(coords) > 0 else 0,
            'latitude': coords[1] if len(coords) > 1 else 0,
        }
        form = TheaterForm(initial=initial)

    theater = _fix_id(theater)
    return render(request, 'theaters/form.html', {
        'form': form, 'action': 'Actualizar',
        'title': f'Editar Teatro #{theater.get("theaterId", "")}', 'theater': theater
    })


def theater_delete(request, theater_id):
    db = get_db()
    try:
        theater = db.theaters.find_one({'_id': ObjectId(theater_id)})
    except InvalidId:
        return redirect('theater_list')
    if request.method == 'POST':
        db.theaters.delete_one({'_id': ObjectId(theater_id)})
        messages.success(request, '🗑️ Teatro eliminado.')
        return redirect('theater_list')
    theater = _fix_id(theater)
    name = theater.get('location', {}).get('address', {}).get('city', 'este teatro')
    return render(request, 'confirm_delete.html', {
        'object_name': f'teatro en {name}',
        'cancel_url': '/theaters/',
    })
