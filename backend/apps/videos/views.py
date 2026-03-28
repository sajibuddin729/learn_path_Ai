from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import VideoResource
from .serializers import VideoResourceSerializer
from .youtube_service import search_videos
from .resource_service import (
    get_lesson_videos, get_wikipedia_summary, get_lesson_explanation,
    get_open_education_links, get_all_lesson_resources
)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_videos_for_step(request, step_id):
    """Get videos for a roadmap step using step-specific search query"""
    language = request.query_params.get('language', 'en')

    from apps.roadmaps.models import RoadmapStep
    try:
        step = RoadmapStep.objects.select_related('roadmap').get(id=step_id)
        topic_name = step.roadmap.topic_name
        step_title = step.title
        
        # Use step's specific video search query if available
        if step.video_search_query and step.video_search_query.strip():
            query = step.video_search_query
        else:
            # Build a SPECIFIC search query combining topic + step title
            # This ensures unique videos for each step
            query = f"{topic_name} {step_title} tutorial"
        
    except RoadmapStep.DoesNotExist:
        return Response({'error': 'Step not found'}, status=404)

    videos_data = search_videos(query, language=language)
    return Response(videos_data)


@api_view(['GET'])
@permission_classes([AllowAny])
def search_videos_api(request):
    """Search YouTube for any query"""
    query = request.query_params.get('q', '')
    language = request.query_params.get('language', 'en')
    if not query:
        return Response({'error': 'q parameter required'}, status=400)
    results = search_videos(query, language=language)
    return Response(results)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_lesson_resources(request):
    """
    Get all resources for a lesson (videos, explanation, external links)
    Query params: lesson (required), topic (required), level (optional)
    """
    lesson = request.query_params.get('lesson', '')
    topic = request.query_params.get('topic', '')
    level = request.query_params.get('level', 'beginner')
    
    if not lesson or not topic:
        return Response({'error': 'lesson and topic parameters required'}, status=400)
    
    resources = get_all_lesson_resources(lesson, topic, level)
    return Response(resources)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_lesson_videos_api(request):
    """
    Get cached/filtered videos for a lesson
    Query params: lesson (required), topic (required), level (optional), max (optional)
    """
    lesson = request.query_params.get('lesson', '')
    topic = request.query_params.get('topic', '')
    level = request.query_params.get('level', 'beginner')
    max_results = int(request.query_params.get('max', 5))
    
    if not lesson or not topic:
        return Response({'error': 'lesson and topic parameters required'}, status=400)
    
    videos = get_lesson_videos(lesson, topic, level, max_results)
    return Response(videos)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_wikipedia_api(request):
    """
    Get Wikipedia summary for a topic
    Query params: topic (required)
    """
    topic = request.query_params.get('topic', '')
    if not topic:
        return Response({'error': 'topic parameter required'}, status=400)
    
    summary = get_wikipedia_summary(topic)
    return Response(summary)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_explanation_api(request):
    """
    Get explanation for a lesson (Wikipedia + AI)
    Query params: lesson (required), topic (required)
    """
    lesson = request.query_params.get('lesson', '')
    topic = request.query_params.get('topic', '')
    
    if not lesson or not topic:
        return Response({'error': 'lesson and topic parameters required'}, status=400)
    
    explanation = get_lesson_explanation(lesson, topic)
    return Response(explanation)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_external_links_api(request):
    """
    Get links to open education resources (Khan Academy, MIT, etc.)
    Query params: topic (required), lesson (optional)
    """
    topic = request.query_params.get('topic', '')
    lesson = request.query_params.get('lesson', '')
    
    if not topic:
        return Response({'error': 'topic parameter required'}, status=400)
    
    links = get_open_education_links(topic, lesson)
    return Response(links)
