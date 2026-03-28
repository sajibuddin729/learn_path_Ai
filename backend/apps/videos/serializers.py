from rest_framework import serializers
from .models import VideoResource, VideoCache, LessonExplanation

class VideoResourceSerializer(serializers.ModelSerializer):
    duration_display = serializers.SerializerMethodField()
    class Meta:
        model = VideoResource
        fields = ['id','youtube_id','youtube_url','embed_url','title','channel_name',
                  'duration_seconds','duration_display','thumbnail_url','language',
                  'difficulty','quality_score','view_count','lesson_title','topic_slug']
    def get_duration_display(self, obj):
        return obj.duration_display()


class VideoCacheSerializer(serializers.ModelSerializer):
    is_expired = serializers.SerializerMethodField()
    class Meta:
        model = VideoCache
        fields = ['id', 'search_query', 'topic_slug', 'lesson_title', 
                  'video_ids', 'expires_at', 'is_expired']
    def get_is_expired(self, obj):
        return obj.is_expired()


class LessonExplanationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonExplanation
        fields = ['id', 'lesson_title', 'topic_slug', 'wikipedia_summary',
                  'ai_explanation', 'ai_simple_explanation', 'related_concepts',
                  'external_links', 'updated_at']
