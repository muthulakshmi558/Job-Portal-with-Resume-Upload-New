from django.shortcuts import render, redirect
from .models import Interview
from employers.models import Job
from accounts.models import JobSeekerProfile
from django import forms

class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['job','candidate','scheduled_date','status']
        widgets = {'scheduled_date': forms.DateTimeInput(attrs={'type':'datetime-local'})}

def schedule_interview(request):
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('interviews:schedule_interview')
    else:
        form = InterviewForm()
    interviews = Interview.objects.all().order_by('-scheduled_date')
    return render(request,'interviews/schedule.html',{'form':form,'interviews':interviews})
