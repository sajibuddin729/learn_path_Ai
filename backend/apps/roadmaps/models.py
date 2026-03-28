from django.db import models
from apps.users.models import User

class Roadmap(models.Model):
    LEVEL_CHOICES = [('beginner','Beginner'),('intermediate','Intermediate'),('advanced','Advanced'),('complete','Complete (All Levels)')]
    topic_name = models.CharField(max_length=200)
    topic_slug = models.SlugField(max_length=200)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='complete')
    title = models.CharField(max_length=300)
    description = models.TextField()
    total_steps = models.IntegerField(default=0)
    estimated_hours = models.FloatField(default=0)
    is_ai_generated = models.BooleanField(default=True)
    is_approved = models.BooleanField(default=True)
    official_docs_url = models.URLField(max_length=500, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['topic_slug', 'level']

    def __str__(self):
        return f"{self.title} ({self.level})"

class RoadmapStep(models.Model):
    DIFFICULTY = [('easy','Easy'),('medium','Medium'),('hard','Hard')]
    roadmap = models.ForeignKey(Roadmap, on_delete=models.CASCADE, related_name='steps')
    order = models.IntegerField()
    title = models.CharField(max_length=300)
    description = models.TextField()
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY, default='easy')
    estimated_minutes = models.IntegerField(default=60)
    # Learning objectives
    objectives = models.JSONField(default=list)
    # Key concepts
    key_concepts = models.JSONField(default=list)
    prerequisites = models.JSONField(default=list)  # list of step orders
    is_milestone = models.BooleanField(default=False)
    # Video search query for step-specific videos
    video_search_query = models.CharField(max_length=500, blank=True, default='')

    class Meta:
        ordering = ['order']
        unique_together = ['roadmap', 'order']

    def __str__(self):
        return f"{self.roadmap.topic_name} > Step {self.order}: {self.title}"

class PracticeTask(models.Model):
    step = models.ForeignKey(RoadmapStep, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=300)
    description = models.TextField()
    difficulty = models.CharField(max_length=10, choices=RoadmapStep.DIFFICULTY, default='easy')
    hints = models.JSONField(default=list)
    solution_outline = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
