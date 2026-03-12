
from django.db import models
from django.contrib.auth.models import User



class Leave(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )

    recruiter = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='leaves'
    )

    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-applied_at']  # latest leave first

    def __str__(self):
        return f"{self.recruiter.username} - {self.start_date} to {self.end_date}"

class Schedule(models.Model):

    recruiter = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    scheduled_date = models.DateField()
    scheduled_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-scheduled_date', '-scheduled_time']

    def __str__(self):
        return f"{self.title} - {self.recruiter.username}"

# JOB MODEL (Extended)

class Job(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    budget = models.FloatField()

    
    skills_required = models.CharField(max_length=300, blank=True, null=True)
    experience_level = models.IntegerField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    status = models.CharField(max_length=50, default="Active")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



# PROPOSAL MODEL (Extended)

class Proposal(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Shortlisted", "Shortlisted"),
        ("Accepted", "Accepted"),
        ("Rejected", "Rejected"),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="proposals")
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE)
    bid_amount = models.FloatField()

    
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.freelancer.username} - {self.job.title}"



# MESSAGE MODEL (No change, just improved)
class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    receiver = models.ForeignKey(
        User,
        related_name="received_messages",
        on_delete=models.CASCADE
    )
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)  # 🔥 Added

    def __str__(self):
        return f"Message from {self.sender.username}"



# PAYMENT MODEL (Extended)

class Payment(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Completed", "Completed"),
        ("Failed", "Failed"),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    amount = models.FloatField()

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Completed")
    paid_at = models.DateTimeField(auto_now_add=True)

    transaction_id = models.CharField(max_length=200, blank=True, null=True)  # 🔥 Added

    def __str__(self):
        return f"Payment for {self.job.title}"
    
    

    


# 🔔 NEW: Notification Model
class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"
    
#interview


class Interview(models.Model):
    recruiter_name = models.CharField(max_length=100)
    freelancer_name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    interview_date = models.DateField()
    interview_time = models.TimeField()
    interview_link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=20, default="Scheduled")

    def __str__(self):
        return self.job_title