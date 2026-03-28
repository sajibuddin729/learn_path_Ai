from rest_framework import serializers
from .models import Roadmap, RoadmapStep, PracticeTask

class PracticeTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = PracticeTask
        fields = ['id','title','description','difficulty','hints','order']

class RoadmapStepSerializer(serializers.ModelSerializer):
    tasks = PracticeTaskSerializer(many=True, read_only=True)
    class Meta:
        model = RoadmapStep
        fields = ['id','order','title','description','difficulty','estimated_minutes',
                  'objectives','key_concepts','prerequisites','is_milestone','video_search_query','tasks']

class RoadmapSerializer(serializers.ModelSerializer):
    steps = RoadmapStepSerializer(many=True, read_only=True)
    class Meta:
        model = Roadmap
        fields = ['id','topic_name','topic_slug','level','title','description',
                  'total_steps','estimated_hours','is_ai_generated','official_docs_url','created_at','steps']
