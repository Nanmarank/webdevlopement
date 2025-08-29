from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Profile, Medicine
from datetime import datetime


# LOGIN VIEW
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            print("✅ User authenticated:", user)
            login(request, user)
            return redirect('home')
        else:
            print("❌ Authentication failed")
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# SIGNUP VIEW
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('home')  # Redirect after signup
    
    return render(request, 'sign.html')


@login_required(login_url='login')
def home(request):
    try:
        profile = Profile.objects.get(user=request.user)
        medicines = profile.medicines.all()
    except Profile.DoesNotExist:
        profile = None
        medicines = []
    
    return render(request, 'home.html', {
        'profile': profile,
        'medicines': medicines
    })


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def create_profile(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        medical_history = request.POST.get('medical_history', '')
        phone = request.POST.get('phone')

        # Basic validation
        if not (name and age and gender and phone):
            return JsonResponse({'success': False, 'message': 'Missing required fields.'})

        try:
            age = int(age)

            # Create or update profile for this user
            profile, created = Profile.objects.get_or_create(
                user=request.user,
                defaults={
                    'name': name,
                    'age': age,
                    'gender': gender,
                    'medical_history': medical_history,
                    'phone': phone,
                }
            )

            if not created:
                # Update existing profile
                profile.name = name
                profile.age = age
                profile.gender = gender
                profile.medical_history = medical_history
                profile.phone = phone
                profile.save()

            return JsonResponse({'success': True, 'message': 'Profile saved successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

    # For GET request
    return render(request, 'profile.html')

@login_required(login_url='login')
def add_medicine(request, profile_id):
    profile = get_object_or_404(Profile, id=profile_id, user=request.user)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        email = request.POST.get('email')

        rt1 = request.POST.get('reminder_time_1')
        rt2 = request.POST.get('reminder_time_2')
        rt3 = request.POST.get('reminder_time_3')

        if not name:
            return JsonResponse({'success': False, 'message': 'Medicine name is required.'})

        def parse_time(t):
            if t:
                # Expect input format "HH:MM" or "HH:MM AM/PM"
                try:
                    return datetime.strptime(t, "%H:%M").time()  # 24-hour input
                except:
                    return datetime.strptime(t, "%I:%M %p").time()  # 12-hour AM/PM
            return None

        try:
            Medicine.objects.create(
                profile=profile,
                name=name,
                description=description,
                reminder_time_1=parse_time(rt1),
                reminder_time_2=parse_time(rt2),
                reminder_time_3=parse_time(rt3),
                email=email or "eswarandurkai@gmail.com"  # default if empty
            )
            return JsonResponse({'success': True, 'message': 'Medicine added successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

    return render(request, 'add_medicine.html', {'profile_id': profile_id})




def delete_medicine(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    profile_id = medicine.profile.id   # save for redirect
    medicine.delete()
    return redirect('home')   # redirect back to home after delete