from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views
 

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('login/', views.login_user, name='login_user'),
    path('dashboard/', views.dashboard_stats, name='dashboard_stats'),

    path('jobs/', views.client_jobs, name='client_jobs'),
    path('jobs/create/', views.create_job, name='create_job'),

    path('messages/', views.client_messages, name='client_messages'),
    path('payments/', views.client_payments, name='client_payments'),

    path('', views.home, name='home'),

    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
    path('job/update/<int:job_id>/', views.update_job, name='update_job'),
    path('job/delete/<int:job_id>/', views.delete_job, name='delete_job'),
    path('job/close/<int:job_id>/', views.close_job, name='close_job'),
    path('job/reopen/<int:job_id>/', views.reopen_job, name='reopen_job'),
    path('proposals/', views.create_proposal, name='create_proposal'),
    path('proposal/accept/<int:proposal_id>/', views.accept_proposal, name='accept_proposal'),
    path('proposal/reject/<int:proposal_id>/', views.reject_proposal, name='reject_proposal'),
    path('job/<int:job_id>/proposals/', views.job_proposals, name='job_proposals'),

    path('message/send/', views.send_message, name='send_message'),
    path('payment/total/', views.total_spent, name='total_spent'),
  
    path('notifications/', views.notifications, name='notifications'),

    path('leave/apply/', views.apply_leave, name='apply_leave'),
    path('leave/my/', views.my_leaves, name='my_leaves'),

    path('schedule/create/', views.create_schedule, name='create_schedule'),
    path('schedule/my/', views.my_schedules, name='my_schedules'),

      path('interview/schedule/', views.schedule_interview),
    path('interviews/', views.get_interviews),
    path('interview/<int:pk>/', views.interview_detail),
    path('interview/update/<int:pk>/', views.update_interview),
    path('interview/delete/<int:pk>/', views.delete_interview),
]

      
    
