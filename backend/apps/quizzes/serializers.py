from rest_framework import serializers
from .models import Quiz, QuizAttempt

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quiz
        fields = ['id','question','option_a','option_b','option_c','option_d','difficulty','order']
        # Note: correct_answer not exposed — checked server-side

class QuizAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quiz
        fields = ['id','question','option_a','option_b','option_c','option_d',
                  'correct_answer','explanation','difficulty']

class QuizAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizAttempt
        fields = ['id','step_id','score','total','answers','attempted_at']
