from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .models import Quiz, QuizAttempt
from .serializers import QuizSerializer, QuizAnswerSerializer, QuizAttemptSerializer
from .ai_quiz import generate_quiz_openai

@api_view(['GET'])
@permission_classes([AllowAny])
def get_quiz(request, step_id):
    quizzes = Quiz.objects.filter(step_id=step_id)
    if quizzes.exists():
        return Response(QuizSerializer(quizzes, many=True).data)

    # Generate with AI
    from apps.roadmaps.models import RoadmapStep
    try:
        step = RoadmapStep.objects.select_related('roadmap').get(id=step_id)
        questions = generate_quiz_openai(
            step.roadmap.topic_name, step.title, step.description, count=5
        )
        saved = []
        for i, q in enumerate(questions):
            obj = Quiz.objects.create(
                step_id=step_id,
                topic_name=step.roadmap.topic_name,
                question=q.get('question',''),
                option_a=q.get('option_a',''),
                option_b=q.get('option_b',''),
                option_c=q.get('option_c',''),
                option_d=q.get('option_d',''),
                correct_answer=q.get('correct_answer','A'),
                explanation=q.get('explanation',''),
                difficulty=q.get('difficulty','easy'),
                order=i
            )
            saved.append(obj)
        return Response(QuizSerializer(saved, many=True).data)
    except Exception as e:
        return Response({'error': str(e)}, status=400)

@api_view(['POST'])
@permission_classes([AllowAny])
def submit_quiz(request, step_id):
    """Submit quiz answers, get score + explanations"""
    answers = request.data.get('answers', {})  # {quiz_id: "A"|"B"|"C"|"D"}
    quizzes = Quiz.objects.filter(step_id=step_id)
    score = 0
    results = []
    for q in quizzes:
        user_answer = answers.get(str(q.id), '')
        is_correct = user_answer.upper() == q.correct_answer
        if is_correct:
            score += 1
        results.append({
            'quiz_id': q.id,
            'question': q.question,
            'user_answer': user_answer,
            'correct_answer': q.correct_answer,
            'is_correct': is_correct,
            'explanation': q.explanation,
        })

    if request.user.is_authenticated:
        QuizAttempt.objects.create(
            user_id=request.user.id,
            step_id=step_id,
            score=score,
            total=quizzes.count(),
            answers=answers,
        )

    return Response({'score': score, 'total': quizzes.count(), 'results': results})
