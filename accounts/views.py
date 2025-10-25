from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from .forms import JobSeekerRegisterForm, JobSeekerProfileForm
from .models import JobSeekerProfile

def register(request):
    if request.method == 'POST':
        user_form = JobSeekerRegisterForm(request.POST)
        profile_form = JobSeekerProfileForm(request.POST, request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request,user)
            return redirect('accounts:profile')
    else:
        user_form = JobSeekerRegisterForm()
        profile_form = JobSeekerProfileForm()
    return render(request,'accounts/register.html',{'user_form':user_form,'profile_form':profile_form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect('accounts:profile')
    return render(request,'accounts/login.html')

def profile(request):
    profile = JobSeekerProfile.objects.get(user=request.user)
    return render(request,'accounts/profile.html',{'profile':profile})

def resume_upload(request):
    profile = JobSeekerProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('accounts:profile')
    else:
        form = JobSeekerProfileForm(instance=profile)
    return render(request,'accounts/resume_upload.html',{'form':form})
