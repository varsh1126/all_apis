from rest_framework import serializers
from .models import Job, Proposal, Message, Payment, Notification
from .models import Leave, Schedule

from django.contrib.auth.models import User

from .models import Interview



# =========================
# USER SERIALIZER
# =========================
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


# =========================
# JOB SERIALIZER
# =========================
class JobSerializer(serializers.ModelSerializer):
    client = UserSerializer(read_only=True)

    class Meta:
        model = Job
        fields = '__all__'
        read_only_fields = ['client', 'created_at']


# =========================
# PROPOSAL SERIALIZER
# =========================
class ProposalSerializer(serializers.ModelSerializer):
    freelancer = UserSerializer(read_only=True)
    job_title = serializers.CharField(source="job.title", read_only=True)

    class Meta:
        model = Proposal
        fields = '__all__'
        read_only_fields = ['status', 'created_at']


# =========================
# MESSAGE SERIALIZER
# =========================
class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    receiver_details = UserSerializer(source="receiver", read_only=True)

    class Meta:
        model = Message
        fields = '__all__'
        read_only_fields = ['timestamp']


# =========================
# PAYMENT SERIALIZER
# =========================
class PaymentSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)

    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ['paid_at']


# =========================
# NOTIFICATION SERIALIZER
# =========================
class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ['created_at']


class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leave
        fields = [
            'id',
            'start_date',
            'end_date',
            'reason',
            'status',
            'applied_at',
        ]
        read_only_fields = [
            'id',
            'recruiter',
            'status',
            'applied_at',
        ]


class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = [
            'id',
            'title',
            'description',
            'scheduled_date',
            'scheduled_time',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'recruiter',
            'created_at',
        ]


class InterviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interview
        fields = '__all__'