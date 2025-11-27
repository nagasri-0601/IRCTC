import json

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse

from .models import Train


@csrf_exempt
def signup_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'})

    data = json.loads(request.body.decode('utf-8'))
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return JsonResponse({'error': 'username and password required'})

    if User.objects.filter(username=username).exists():
        return JsonResponse({'error': 'username already exists'})

    user = User.objects.create_user(username=username, password=password)
    return JsonResponse({'message': 'user created', 'user_id': user.id})


@csrf_exempt
def login_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'})

    data = json.loads(request.body.decode('utf-8'))
    username = data.get('username')
    password = data.get('password')

    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse({'error': 'invalid credentials'})

    login(request, user)
    return JsonResponse({'message': 'login ok', 'user_id': user.id})


@csrf_exempt
@login_required
@user_passes_test(lambda u: u.is_staff)
def add_train_view(request):

    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)

    data = json.loads(request.body.decode('utf-8'))

    train = Train.objects.create(
        number=data.get('number'),
        name=data.get('name'),
        source=data.get('source'),
        destination=data.get('destination'),
        total_seats=data.get('total_seats', 100)
    )

    return JsonResponse({'message': 'Train added successfully', 'train_id': train.id})




@csrf_exempt
def search_trains_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'})

    data = json.loads(request.body.decode('utf-8'))
    source = data.get('source')
    destination = data.get('destination')

    if not source or not destination:
        return JsonResponse({'error': 'source and destination required'})

    trains = Train.objects.filter(
        source__iexact=source,
        destination__iexact=destination
    )

    result = []
    for t in trains:
        result.append({
            'id': t.id,
            'number': t.number,
            'name': t.name,
            'source': t.source,
            'destination': t.destination,
            'total_seats': t.total_seats,
        })

    return JsonResponse({'trains': result})

@csrf_exempt
def logout_train_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'})

    if not request.user.is_authenticated:
        return JsonResponse({'error': 'not logged in'})

    from django.contrib.auth import logout as auth_logout
    auth_logout(request)
    return JsonResponse({'message': 'logout ok'})

@csrf_exempt
def booking_view(request):
    return JsonResponse({'message': 'Booking functionality not implemented yet'})   
@csrf_exempt
def train_view(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'GET only'})

    source = request.GET.get('source')
    destination = request.GET.get('destination')

    if not source or not destination:
        return JsonResponse({'error': 'source and destination required'})

    trains = Train.objects.filter(
        source__iexact=source,
        destination__iexact=destination
    )                           
    result = []
    for t in trains:
        result.append({     
            'id': t.id,
            'number': t.number,
            'name': t.name,
            'source': t.source,
            'destination': t.destination,
            'total_seats': t.total_seats,
        })
    return JsonResponse({'trains': result})

@csrf_exempt        
def booking_view(request):
    return JsonResponse({'message': 'Booking functionality not implemented yet'})
@csrf_exempt        
def cancel_view(request):
    return JsonResponse({'message': 'Booking functionality not implemented yet'})
