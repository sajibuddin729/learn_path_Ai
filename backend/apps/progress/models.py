from django.db import models
from apps.users.models import User

class UserRoadmap(models.Model):
    """User's enrolled roadmaps"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrolled_roadmaps')
    roadmap_id = models.IntegerField()
    topic_name = models.CharField(max_length=200)
    topic_slug = models.SlugField()
    started_at = models.DateTimeField(auto_now_add=True)
    last_accessed = models.DateTimeField(auto_now=True)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ['user', 'roadmap_id']

    def completion_percent(self):
        total = StepProgress.objects.filter(user_roadmap=self).count()
        if total == 0:
            return 0
        done = StepProgress.objects.filter(user_roadmap=self, is_completed=True).count()
        return round((done / total) * 100)

class StepProgress(models.Model):
    user_roadmap = models.ForeignKey(UserRoadmap, on_delete=models.CASCADE, related_name='step_progress')
    step_id = models.IntegerField()
    step_order = models.IntegerField()
    step_title = models.CharField(max_length=300)
    is_watched = models.BooleanField(default=False)
    is_completed = models.BooleanField(default=False)
    watched_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    time_spent_minutes = models.IntegerField(default=0)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ['user_roadmap', 'step_id']
        ordering = ['step_order']

class DailyActivity(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_activities')
    date = models.DateField()
    minutes_spent = models.IntegerField(default=0)
    steps_completed = models.IntegerField(default=0)
    videos_watched = models.IntegerField(default=0)

    class Meta:
        unique_together = ['user', 'date']
