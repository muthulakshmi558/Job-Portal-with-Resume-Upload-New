from django.db import models
from accounts.models import JobSeekerProfile
from employers.models import Job

class Interview(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    candidate = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE)
    scheduled_date = models.DateTimeField()
    status = models.CharField(max_length=50, choices=(('Pending','Pending'), ('Done','Done')))

    def __str__(self):
        return f"{self.candidate.user.username} - {self.job.title}"
