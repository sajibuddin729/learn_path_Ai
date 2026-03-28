from django.db import models

class Quiz(models.Model):
    step_id = models.IntegerField(db_index=True)
    topic_name = models.CharField(max_length=200)
    question = models.TextField()
    option_a = models.CharField(max_length=400)
    option_b = models.CharField(max_length=400)
    option_c = models.CharField(max_length=400)
    option_d = models.CharField(max_length=400)
    correct_answer = models.CharField(max_length=1, choices=[('A','A'),('B','B'),('C','C'),('D','D')])
    explanation = models.TextField()
    difficulty = models.CharField(max_length=10, default='easy')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

class QuizAttempt(models.Model):
    user_id = models.IntegerField()
    step_id = models.IntegerField()
    score = models.IntegerField()
    total = models.IntegerField()
    answers = models.JSONField(default=dict)
    attempted_at = models.DateTimeField(auto_now_add=True)
