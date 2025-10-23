from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.conf import settings
from pages.models import Profile
from .models import Job
from .forms import JobForm


# ✅ EMPLOYER LOGIN
def employer_login_view(request):
    if request.user.is_authenticated:
        # Kung naka-login na at employer, diretso sa dashboard
        if hasattr(request.user, 'profile') and request.user.profile.role == 'employer':
            return redirect('/employer/dashboard/')
        else:
            return redirect('/dashboard/')

    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            # ✅ Check role
            if hasattr(user, 'profile') and user.profile.role == 'employer':
                auth_login(request, user)
                # ✅ Respect ?next= kung meron, else go to dashboard
                next_url = request.GET.get('next') or '/employer/dashboard/'
                return redirect(next_url)
            else:
                messages.error(request, "Access denied. This login is for employers only.")
                return redirect('/employer/login/')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'employer/login_employer.html', {'form': form})


# ✅ EMPLOYER LOGOUT
def employer_logout(request):
    auth_logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('/employer/login/')


# ✅ EMPLOYER DASHBOARD
@login_required(login_url='/employer/login/')
def employer_dashboard(request):
    profile = getattr(request.user, 'profile', None)
    if not profile or profile.role != 'employer':
        messages.error(request, "Access denied. Employers only.")
        return redirect('dashboard')

    job_count = Job.objects.filter(employer=request.user).count()
    return render(request, 'employer/dashboard.html', {'job_count': job_count})


# ✅ POST JOB
@login_required(login_url='/employer/login/')
def post_job(request):
    profile = getattr(request.user, 'profile', None)
    if not profile or profile.role != 'employer':
        messages.error(request, "Access denied.")
        return redirect('dashboard')

    form = JobForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        job = form.save(commit=False)
        job.employer = request.user
        job.save()
        messages.success(request, "Job posted successfully!")
        return redirect('/employer/my-jobs/')
    return render(request, 'employer/post_job.html', {'form': form})


# ✅ MY JOBS
@login_required(login_url='/employer/login/')
def my_jobs(request):
    profile = getattr(request.user, 'profile', None)
    if not profile or profile.role != 'employer':
        messages.error(request, "Access denied.")
        return redirect('dashboard')

    jobs = Job.objects.filter(employer=request.user)
    return render(request, 'employer/my_jobs.html', {'jobs': jobs})
