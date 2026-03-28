from django.db import models
from django.utils import timezone
from datetime import timedelta

class VideoResource(models.Model):
    LANGUAGE_CHOICES = [('en','English'),('bn','Bangla'),('hi','Hindi'),('ur','Urdu'),('ar','Arabic'),('other','Other')]
    step_id = models.IntegerField(db_index=True, null=True, blank=True)
    lesson_title = models.CharField(max_length=300, db_index=True, default='')
    topic_slug = models.SlugField(max_length=200)
    youtube_id = models.CharField(max_length=20, unique=True)
    youtube_url = models.URLField()
    embed_url = models.URLField()
    title = models.CharField(max_length=400)
    channel_name = models.CharField(max_length=200)
    duration_seconds = models.IntegerField(default=0)
    thumbnail_url = models.URLField(blank=True)
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES, default='en')
    difficulty = models.CharField(max_length=10, default='beginner')
    quality_score = models.FloatField(default=0)
    view_count = models.BigIntegerField(default=0)
    like_count = models.BigIntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-quality_score']
        indexes = [
            models.Index(fields=['lesson_title', 'topic_slug']),
        ]

    def duration_display(self):
        m, s = divmod(self.duration_seconds, 60)
        h, m = divmod(m, 60)
        if h:
            return f"{h}h {m}m"
        return f"{m}m {s}s"

    def is_cache_valid(self, days=30):
        """Check if cache is still valid (30 days)"""
        return self.updated_at > timezone.now() - timedelta(days=days)

    def __str__(self):
        return self.title


class VideoCache(models.Model):
    """Cache for video search results - expires after 30 days"""
    search_query = models.CharField(max_length=300, db_index=True)
    topic_slug = models.SlugField(max_length=200, blank=True)
    lesson_title = models.CharField(max_length=300, blank=True)
    video_ids = models.JSONField(default=list)  # List of youtube_ids
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField()

    class Meta:
        unique_together = ['search_query', 'topic_slug']

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(days=30)
        super().save(*args, **kwargs)

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"Cache: {self.search_query}"


class LessonExplanation(models.Model):
    """Cached AI/Wikipedia explanations for lessons"""
    lesson_title = models.CharField(max_length=300, db_index=True)
    topic_slug = models.SlugField(max_length=200)
    wikipedia_summary = models.TextField(blank=True)
    ai_explanation = models.TextField(blank=True)
    ai_simple_explanation = models.TextField(blank=True)
    related_concepts = models.JSONField(default=list)
    external_links = models.JSONField(default=list)  # Khan Academy, MIT, etc.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['lesson_title', 'topic_slug']

    def __str__(self):
        return f"Explanation: {self.lesson_title}"
