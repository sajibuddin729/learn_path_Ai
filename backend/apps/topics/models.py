from django.db import models

class Category(models.Model):
    """Top-level category: Academic, Technology, Arts, etc."""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=10, default='📚')
    color = models.CharField(max_length=20, default='#6366F1')
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order','name']
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

class Topic(models.Model):
    LEVEL_CHOICES = [
        ('elementary','Elementary (Class 1-5)'),
        ('middle','Middle School (Class 6-8)'),
        ('high','High School (Class 9-12)'),
        ('undergraduate','Undergraduate'),
        ('graduate','Graduate/Masters'),
        ('phd','PhD/Research'),
        ('professional','Professional/Industry'),
        ('any','Any Level'),
    ]
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='topics')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=10, default='📖')
    description = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='any')
    tags = models.JSONField(default=list)  # e.g. ["python","programming","backend"]
    is_trending = models.BooleanField(default=False)
    learner_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-learner_count', 'name']

    def __str__(self):
        return self.name

class TopicSuggestion(models.Model):
    """User-submitted topic suggestions"""
    query = models.CharField(max_length=300)
    suggested_by = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
