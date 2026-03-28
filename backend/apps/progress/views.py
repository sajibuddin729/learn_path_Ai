from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils import timezone
from .models import UserRoadmap, StepProgress, DailyActivity
from .serializers import UserRoadmapSerializer, StepProgressSerializer, DailyActivitySerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    """User's learning dashboard"""
    user = request.user
    roadmaps = UserRoadmap.objects.filter(user=user).order_by('-last_accessed')[:10]
    activities = DailyActivity.objects.filter(user=user).order_by('-date')[:7]
    total_steps = StepProgress.objects.filter(user_roadmap__user=user, is_completed=True).count()
    total_videos = StepProgress.objects.filter(user_roadmap__user=user, is_watched=True).count()
    return Response({
        'roadmaps': UserRoadmapSerializer(roadmaps, many=True).data,
        'recent_activity': DailyActivitySerializer(activities, many=True).data,
        'total_steps_completed': total_steps,
        'total_videos_watched': total_videos,
        'streak_days': user.streak_days,
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def enroll_roadmap(request):
    roadmap_id = request.data.get('roadmap_id')
    topic_name = request.data.get('topic_name', '')
    topic_slug = request.data.get('topic_slug', '')
    ur, created = UserRoadmap.objects.get_or_create(
        user=request.user, roadmap_id=roadmap_id,
        defaults={'topic_name': topic_name, 'topic_slug': topic_slug}
    )
    return Response(UserRoadmapSerializer(ur).data, status=201 if created else 200)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_step(request):
    """Mark a step as watched or completed"""
    step_id = request.data.get('step_id')
    step_order = request.data.get('step_order', 0)
    step_title = request.data.get('step_title', '')
    roadmap_id = request.data.get('roadmap_id')
    action = request.data.get('action', 'complete')  # 'watch' or 'complete'

    ur = UserRoadmap.objects.filter(user=request.user, roadmap_id=roadmap_id).first()
    if not ur:
        return Response({'error': 'Not enrolled'}, status=400)

    sp, _ = StepProgress.objects.get_or_create(
        user_roadmap=ur, step_id=step_id,
        defaults={'step_order': step_order, 'step_title': step_title}
    )

    now = timezone.now()
    if action == 'watch':
        sp.is_watched = True
        sp.watched_at = now
    elif action == 'complete':
        sp.is_completed = True
        sp.completed_at = now
        sp.is_watched = True

    sp.save()

    # Update daily activity
    today = now.date()
    activity, _ = DailyActivity.objects.get_or_create(user=request.user, date=today)
    if action == 'complete':
        activity.steps_completed += 1
    elif action == 'watch':
        activity.videos_watched += 1
    activity.save()

    # Update streak
    _update_streak(request.user)

    return Response(StepProgressSerializer(sp).data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def roadmap_progress(request, roadmap_id):
    ur = UserRoadmap.objects.filter(user=request.user, roadmap_id=roadmap_id).first()
    if not ur:
        return Response({'enrolled': False, 'completion_percent': 0, 'steps': []})
    return Response({
        'enrolled': True,
        **UserRoadmapSerializer(ur).data
    })

def _update_streak(user):
    from datetime import date, timedelta
    today = date.today()
    yesterday = today - timedelta(days=1)
    if user.last_active == yesterday:
        user.streak_days += 1
    elif user.last_active != today:
        user.streak_days = 1
    user.last_active = today
    user.save(update_fields=['streak_days', 'last_active'])
