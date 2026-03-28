from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import ChatSession, ChatMessage
from .ai_service import chat_with_tutor, generate_notes, generate_explanation, get_official_doc_url
import uuid

@api_view(['POST'])
@permission_classes([AllowAny])
def chat(request):
    """Chat with AI tutor"""
    message = request.data.get('message', '').strip()
    topic = request.data.get('topic', 'General')
    step_title = request.data.get('step_title', '')
    step_desc = request.data.get('step_desc', '')
    session_key = request.data.get('session_key') or str(uuid.uuid4())

    if not message:
        return Response({'error': 'message required'}, status=400)

    # Get or create session
    session, _ = ChatSession.objects.get_or_create(
        session_key=session_key,
        defaults={
            'user_id': request.user.id if request.user.is_authenticated else None,
            'topic_name': topic,
            'step_title': step_title,
        }
    )

    # Get conversation history (last 10 messages)
    history = list(ChatMessage.objects.filter(session=session).order_by('-timestamp')[:10])
    history.reverse()
    messages = [{'role': m.role, 'content': m.content} for m in history]
    messages.append({'role': 'user', 'content': message})

    # Save user message
    ChatMessage.objects.create(session=session, role='user', content=message)

    # Get AI response
    response_text = chat_with_tutor(messages, topic, step_title, step_desc)

    # Save AI response
    ChatMessage.objects.create(session=session, role='assistant', content=response_text)

    return Response({
        'response': response_text,
        'session_key': session_key,
    })

@api_view(['POST'])
@permission_classes([AllowAny])
def generate_notes_api(request):
    topic = request.data.get('topic', '')
    step_title = request.data.get('step_title', '')
    step_desc = request.data.get('step_desc', '')
    notes = generate_notes(topic, step_title, step_desc)
    return Response({'notes': notes})

@api_view(['POST'])
@permission_classes([AllowAny])
def explain(request):
    topic = request.data.get('topic', '')
    concept = request.data.get('concept', '')
    level = request.data.get('level', 'simple')
    explanation = generate_explanation(topic, concept, level)
    return Response({'explanation': explanation})

@api_view(['GET'])
@permission_classes([AllowAny])
def get_doc_url_api(request):
    topic = request.query_params.get('topic', '')
    if not topic:
        return Response({'error': 'topic required'}, status=400)
    url = get_official_doc_url(topic)
    return Response({'url': url})

@api_view(['GET'])
@permission_classes([AllowAny])
def chat_history(request, session_key):
    session = ChatSession.objects.filter(session_key=session_key).first()
    if not session:
        return Response({'messages': []})
    messages = ChatMessage.objects.filter(session=session).order_by('timestamp')
    return Response({'messages': [{'role': m.role, 'content': m.content, 'timestamp': m.timestamp} for m in messages]})
