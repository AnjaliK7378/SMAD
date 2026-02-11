from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import Profile
from django.http import JsonResponse
from .models import Trip

def book_trip(request):
    if request.method == "POST":
        source = request.POST.get('source')
        destination = request.POST.get('destination')
        date = request.POST.get('date')
        
        # Save or update the trip for the logged-in user
        trip, created = Trip.objects.get_or_create(user=request.user)
        trip.current_destination = destination
        trip.status = "Confirmed"
        trip.save()
        
        return JsonResponse({'status': 'success'})

def register_view(request):
    if request.method == "POST":
        # Grabbing data using the 'name' attributes we added
        uname = request.POST.get('username')
        uemail = request.POST.get('email')
        upass = request.POST.get('password')
        uinterest = request.POST.get('interest')
        ubudget = request.POST.get('budget')

        # Create user and profile in DB
        user = User.objects.create_user(username=uname, email=uemail, password=upass)
        Profile.objects.create(user=user, interest=uinterest, budget=ubudget)
        
        return redirect('login')
    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        # Get 'username' instead of 'email'
        uname = request.POST.get('username') 
        upass = request.POST.get('password')
        
        # Authenticate using the username
        user = authenticate(username=uname, password=upass)
        
        if user is not None:
            login(request, user)
            return redirect(f'/dashboard/?name={user.username}&interest={user.profile.interest}')
        else:
            return render(request, 'login.html', {'error': 'Invalid Credentials'})
    return render(request, 'login.html')
    
def dashboard_view(request):
    user_profile = request.user.profile 
    
    context = {
        'username': request.user.username,
        'interest': user_profile.interest,
        'budget': user_profile.budget,
    }
    return render(request, 'index.html',context)