# feedback/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Page URLs (open in browser)
    path('', views.user_feedback_page, name='user-feedback'),          # http://localhost:8000/
    path('admin-panel/', views.admin_feedback_page, name='admin-feedback'),  # http://localhost:8000/admin-panel/

    # API URLs (called by JavaScript fetch())
    path('api/submit-feedback/', views.submit_feedback, name='submit-feedback'),
    path('api/get-feedbacks/', views.get_feedbacks, name='get-feedbacks'),
    path('api/reply-feedback/', views.reply_feedback, name='reply-feedback'),
]