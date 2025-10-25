from django.shortcuts import render, redirect
from .models import Job
from .forms import JobPostForm
from accounts.models import JobSeekerProfile

def post_job(request):
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            return redirect('employers:job_list')
    else:
        form = JobPostForm()
    return render(request,'employers/post_job.html',{'form':form})

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_on')
    return render(request,'employers/job_list.html',{'jobs':jobs})

def applicant_list(request, job_id):
    job = Job.objects.get(id=job_id)
    applicants = JobSeekerProfile.objects.all()  # optionally filter by applied jobs
    return render(request,'employers/applicant_list.html',{'job':job,'applicants':applicants})
