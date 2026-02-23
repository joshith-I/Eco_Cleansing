# feedback/views.py

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt  # Only for testing; remove in production
from django.shortcuts import render
from .models import Feedback


# ─────────────────────────────────────────────
# Page Views (serve HTML pages)
# ─────────────────────────────────────────────

def user_feedback_page(request):
    """Serves the user feedback form page"""
    return render(request, 'feedback/user_feedback.html')


def admin_feedback_page(request):
    """Serves the admin feedback dashboard page"""
    return render(request, 'feedback/admin_feedback_reply.html')


# ─────────────────────────────────────────────
# API Views (called by JavaScript fetch())
# ─────────────────────────────────────────────

@csrf_exempt  # ⚠️ Remove this in production — the HTML already sends the CSRF token
def submit_feedback(request):
    """
    Receives feedback from the user form.
    Expects JSON: { "rating": 4, "comment": "Great service!" }
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)  # Parse JSON sent from JavaScript

            rating = data.get('rating')
            comment = data.get('comment', '')

            # Basic validation
            if not rating or int(rating) < 1 or int(rating) > 5:
                return JsonResponse({'success': False, 'error': 'Invalid rating'}, status=400)

            # Save to database
            Feedback.objects.create(
                rating=int(rating),
                comment=comment
            )

            return JsonResponse({'success': True, 'message': 'Feedback saved!'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)


def get_feedbacks(request):
    """
    Returns all feedbacks as JSON for the admin dashboard.
    """
    if request.method == 'GET':
        feedbacks = Feedback.objects.all().order_by('-created_at')  # Newest first

        # Calculate stats
        total = feedbacks.count()
        pending = feedbacks.filter(replied=False).count()
        avg = round(sum(f.rating for f in feedbacks) / total, 1) if total > 0 else 0

        # Build list of feedback data
        feedback_list = []
        for fb in feedbacks:
            feedback_list.append({
                'id': fb.id,
                'rating': fb.rating,
                'comment': fb.comment,
                'reply': fb.reply,
                'replied': fb.replied,
                'created_at': fb.created_at.strftime('%b %d, %Y %I:%M %p'),  # e.g. Jan 01, 2025 02:30 PM
            })

        return JsonResponse({
            'success': True,
            'total': total,
            'average': avg,
            'pending': pending,
            'feedbacks': feedback_list
        })

    return JsonResponse({'error': 'Only GET allowed'}, status=405)


@csrf_exempt  # ⚠️ Remove this in production
def reply_feedback(request):
    """
    Admin sends a reply to a specific feedback.
    Expects JSON: { "feedback_id": 3, "reply": "Thank you!" }
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            feedback_id = data.get('feedback_id')
            reply_text = data.get('reply', '').strip()

            if not reply_text:
                return JsonResponse({'success': False, 'error': 'Reply cannot be empty'}, status=400)

            # Find the feedback and update it
            feedback = Feedback.objects.get(id=feedback_id)
            feedback.reply = reply_text
            feedback.replied = True
            feedback.save()

            return JsonResponse({'success': True, 'message': 'Reply sent!'})

        except Feedback.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Feedback not found'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)