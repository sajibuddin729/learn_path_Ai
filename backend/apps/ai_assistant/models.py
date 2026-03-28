from django.db import models

class ChatSession(models.Model):
    user_id = models.IntegerField(null=True, blank=True)
    session_key = models.CharField(max_length=100)
    topic_name = models.CharField(max_length=200, blank=True)
    step_title = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class ChatMessage(models.Model):
    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=10, choices=[('user','user'),('assistant','assistant')])
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']
