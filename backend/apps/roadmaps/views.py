from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.utils.text import slugify
from .models import Roadmap, RoadmapStep, PracticeTask
from .serializers import RoadmapSerializer
from .ai_generator import generate_roadmap_data
from apps.ai_assistant.ai_service import get_official_doc_url

@api_view(['POST'])
@permission_classes([AllowAny])
def generate_roadmap(request):
    """
    Generate AI roadmap for any topic.
    POST { "topic": "Python", "level": "complete" }
    """
    topic = request.data.get('topic', '').strip()
    level = request.data.get('level', 'complete')

    if not topic:
        return Response({'error': 'topic is required'}, status=400)

    slug = slugify(topic)

    # Check cache
    existing = Roadmap.objects.filter(topic_slug=slug, level=level).first()
    if existing:
        return Response(RoadmapSerializer(existing).data)

    # Generate with AI
    data = generate_roadmap_data(topic, level)

    # Save to DB
    roadmap = Roadmap.objects.create(
        topic_name=topic,
        topic_slug=slug,
        level=level,
        title=data.get('title', f'Learn {topic}'),
        description=data.get('description', ''),
        estimated_hours=data.get('estimated_hours', 0),
        official_docs_url=get_official_doc_url(topic),
        total_steps=len(data.get('steps', [])),
    )

    for step_data in data.get('steps', []):
        step = RoadmapStep.objects.create(
            roadmap=roadmap,
            order=step_data.get('order', 0),
            title=step_data.get('title', ''),
            description=step_data.get('description', ''),
            difficulty=step_data.get('difficulty', 'easy'),
            estimated_minutes=step_data.get('estimated_minutes', 60),
            objectives=step_data.get('objectives', []),
            key_concepts=step_data.get('key_concepts', []),
            prerequisites=step_data.get('prerequisites', []),
            is_milestone=step_data.get('is_milestone', False),
            video_search_query=step_data.get('video_search_query', ''),
        )
        for task_data in step_data.get('tasks', []):
            PracticeTask.objects.create(
                step=step,
                title=task_data.get('title', ''),
                description=task_data.get('description', ''),
                difficulty=task_data.get('difficulty', 'easy'),
                hints=task_data.get('hints', []),
                order=task_data.get('order', 0),
            )

    return Response(RoadmapSerializer(roadmap).data, status=201)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_roadmap(request, topic_slug):
    level = request.query_params.get('level', 'complete')
    roadmap = Roadmap.objects.filter(topic_slug=topic_slug, level=level).first()
    if not roadmap:
        return Response({'error': 'Roadmap not found. Generate it first.'}, status=404)
    return Response(RoadmapSerializer(roadmap).data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_step(request, step_id):
    try:
        step = RoadmapStep.objects.prefetch_related('tasks').get(id=step_id)
        from .serializers import RoadmapStepSerializer
        return Response(RoadmapStepSerializer(step).data)
    except RoadmapStep.DoesNotExist:
        return Response({'error': 'Step not found'}, status=404)
