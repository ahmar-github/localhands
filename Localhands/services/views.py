from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, JobForm
from .models import Job, CATEGORY_CHOICES

def home(request):
    return render(request, 'services/home.html', {'categories': CATEGORY_CHOICES})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'services/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'services/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def add_job(request):
    try:
        user_profile = request.user.profile
    except Exception:
        return redirect('job_feed')

    # Strictly protect the view so only providers can enter
    if user_profile.role != 'PROVIDER':
        return redirect('job_feed')
        
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            return redirect('job_feed')
    else:
        form = JobForm()
    return render(request, 'services/add_job.html', {'form': form})

def job_feed(request):
    jobs = Job.objects.all().order_by('-created_at')
    
    selected_cat = request.GET.get('category')
    location_query = request.GET.get('location')
    
    if selected_cat:
        jobs = jobs.filter(category=selected_cat)
    if location_query:
        jobs = jobs.filter(location=location_query)
        
    return render(request, 'services/job_feed.html', {
        'jobs': jobs,
        'categories': CATEGORY_CHOICES
    })