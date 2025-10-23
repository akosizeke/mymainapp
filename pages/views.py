# pages/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import CustomUserCreationForm
from .models import Profile


# --- HOME VIEW ---
def home_view(request):
    # Kapag naka-login na ang user, diretso sa dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')
    # Kung hindi pa naka-login, ipakita ang homepage
    return render(request, 'pages/home.html')


# --- DASHBOARD VIEW ---
@login_required
def dashboard_view(request):
    # Role-based dashboard redirection
    if hasattr(request.user, 'profile'):
        if request.user.profile.role == 'employer':
            return redirect('/employer/dashboard/')
    return render(request, 'pages/dashboard.html')


# --- REGISTER VIEW ---
def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        role = request.POST.get('role', 'applicant')  # kunin ang role mula sa form
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, role=role)  # gumawa ng profile entry
            login(request, user)
            if role == 'employer':
                return redirect('/employer/dashboard/')
            return redirect('dashboard')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'pages/register.html', {'form': form})


# --- LOGIN VIEW ---
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # ✅ Redirect depende sa role
            if hasattr(user, 'profile') and user.profile.role == 'employer':
                return redirect('/employer/dashboard/')
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'pages/login.html', {'form': form})



# --- LOGOUT VIEW ---
def logout_view(request):
    logout(request)
    return redirect('home')


# --- NAVIGATION VIEWS ---
def general_info_view(request):
    """Nagre-render ng General Info page."""
    return render(request, 'pages/general_info.html')


def government_view(request):
    """Nagre-render ng Government page."""
    return render(request, 'pages/government.html')


def contact_us_view(request):
    """Nagre-render ng Contact Us page."""
    return render(request, 'pages/contact_us.html')
