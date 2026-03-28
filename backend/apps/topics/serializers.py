from rest_framework import serializers
from .models import Category, Topic

class CategorySerializer(serializers.ModelSerializer):
    topic_count = serializers.IntegerField(source='topics.count', read_only=True)
    class Meta:
        model = Category
        fields = ['id','name','slug','icon','color','description','topic_count']

class TopicSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_icon = serializers.CharField(source='category.icon', read_only=True)
    class Meta:
        model = Topic
        fields = ['id','name','slug','icon','description','level','tags',
                  'is_trending','learner_count','category','category_name','category_icon']
