from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Count
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Interview
from .serializers import InterviewSerializer
from rest_framework.permissions import AllowAny

from .models import Job, Proposal, Message, Payment, Leave, Schedule
from .serializers import (
    JobSerializer, PaymentSerializer, ProposalSerializer, MessageSerializer,
    LeaveSerializer, ScheduleSerializer
)


# =========================
# AUTHENTICATION
# =========================
@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            }
        })
    return Response({'error': 'Invalid credentials'}, status=401)


# =========================
# GENERAL
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def home(request):
    return Response({"message": "Welcome to the API"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    jobs_count = Job.objects.filter(client=request.user).count()
    active_jobs = Job.objects.filter(client=request.user, status='Active').count()
    total_spent = Payment.objects.filter(job__client=request.user).aggregate(Sum('amount'))['amount__sum'] or 0
    
    return Response({
        'total_jobs': jobs_count,
        'active_jobs': active_jobs,
        'total_spent': total_spent
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def notifications(request):
    return Response([])


# =========================
# JOBS
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_jobs(request):
    jobs = Job.objects.filter(client=request.user)
    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_job(request):
    serializer = JobSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(client=request.user)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def job_detail(request, job_id):
    try:
        job = Job.objects.get(id=job_id, client=request.user)
        serializer = JobSerializer(job)
        return Response(serializer.data)
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id, client=request.user)
        serializer = JobSerializer(job, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id, client=request.user)
        job.delete()
        return Response({"message": "Job deleted"})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def close_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id, client=request.user)
        job.status = "Closed"
        job.save()
        return Response({"message": "Job closed"})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def reopen_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id, client=request.user)
        job.status = "Active"
        job.save()
        return Response({"message": "Job reopened"})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=404)


# =========================
# PROPOSALS
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def job_proposals(request, job_id):
    try:
        proposals = Proposal.objects.filter(job__id=job_id, job__client=request.user)
        serializer = ProposalSerializer(proposals, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({"error": str(e)}, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_proposal(request):
    serializer = ProposalSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(freelancer=request.user)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def accept_proposal(request, proposal_id):
    try:
        proposal = Proposal.objects.get(id=proposal_id)
        proposal.status = "Accepted"
        proposal.save()
        return Response({"message": "Proposal accepted"})
    except Proposal.DoesNotExist:
        return Response({"error": "Proposal not found"}, status=404)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def reject_proposal(request, proposal_id):
    try:
        proposal = Proposal.objects.get(id=proposal_id)
        proposal.status = "Rejected"
        proposal.save()
        return Response({"message": "Proposal rejected"})
    except Proposal.DoesNotExist:
        return Response({"error": "Proposal not found"}, status=404)


# =========================
# MESSAGES
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_messages(request):
    messages = Message.objects.filter(
        sender=request.user
    ) | Message.objects.filter(
        receiver=request.user
    )
    serializer = MessageSerializer(messages, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def send_message(request):
    serializer = MessageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(sender=request.user)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


# =========================
# PAYMENTS
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def client_payments(request):
    try:
        payments = Payment.objects.filter(job__client=request.user)
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data, status=200)
    except Exception as e:
        return Response({"error": str(e)}, status=500)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def total_spent(request):
    total = Payment.objects.filter(
        job__client=request.user
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    return Response({"total_spent": total})


# =========================
# LEAVES
# =========================
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def apply_leave(request):
    serializer = LeaveSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(recruiter=request.user)
        return Response(
            {
                "message": "Leave applied successfully",
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_leaves(request):
    leaves = Leave.objects.filter(recruiter=request.user).order_by('-id')
    serializer = LeaveSerializer(leaves, many=True)
    return Response(
        {
            "count": leaves.count(),
            "data": serializer.data
        },
        status=status.HTTP_200_OK
    )


# =========================
# SCHEDULES
# =========================
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_schedule(request):
    serializer = ScheduleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(recruiter=request.user)
        return Response(
            {
                "message": "Schedule created successfully",
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_schedules(request):
    schedules = Schedule.objects.filter(recruiter=request.user).order_by('-id')
    serializer = ScheduleSerializer(schedules, many=True)
    return Response(
        {
            "count": schedules.count(),
            "data": serializer.data
        },
        status=status.HTTP_200_OK
    )

#interview
@api_view(['POST'])
@permission_classes([AllowAny])
def schedule_interview(request):
    serializer = InterviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_interviews(request):
    interviews = Interview.objects.all()
    serializer = InterviewSerializer(interviews, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def interview_detail(request, pk):
    try:
        interview = Interview.objects.get(pk=pk)
    except Interview.DoesNotExist:
        return Response({"error": "Interview not found"})
    
    serializer = InterviewSerializer(interview)
    return Response(serializer.data)

@api_view(['PUT'])
@permission_classes([AllowAny])
def update_interview(request, pk):
    try:
        interview = Interview.objects.get(pk=pk)
    except Interview.DoesNotExist:
        return Response({"error": "Interview not found"})
    
    serializer = InterviewSerializer(interview, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['DELETE'])
@permission_classes([AllowAny])
def delete_interview(request, pk):
    try:
        interview = Interview.objects.get(pk=pk)
    except Interview.DoesNotExist:
        return Response({"error": "Interview not found"})
    
    interview.delete()
    return Response({"message": "Interview deleted"})
