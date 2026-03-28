from rest_framework import serializers
from .models import UserRoadmap, StepProgress, DailyActivity

class StepProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = StepProgress
        fields = ['id','step_id','step_order','step_title','is_watched','is_completed',
                  'watched_at','completed_at','time_spent_minutes','notes']

class UserRoadmapSerializer(serializers.ModelSerializer):
    step_progress = StepProgressSerializer(many=True, read_only=True)
    completion_percent = serializers.SerializerMethodField()
    class Meta:
        model = UserRoadmap
        fields = ['id','roadmap_id','topic_name','topic_slug','started_at',
                  'last_accessed','is_completed','completion_percent','step_progress']
    def get_completion_percent(self, obj):
        return obj.completion_percent()

class DailyActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyActivity
        fields = ['date','minutes_spent','steps_completed','videos_watched']
