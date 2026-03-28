from rest_framework import generics, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Topic
from .serializers import CategorySerializer, TopicSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]

class TopicListView(generics.ListAPIView):
    queryset = Topic.objects.select_related('category').all()
    serializer_class = TopicSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'level', 'is_trending']
    search_fields = ['name', 'description', 'tags']
    ordering_fields = ['learner_count', 'name', 'created_at']

class TopicDetailView(generics.RetrieveAPIView):
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'

@api_view(['GET'])
@permission_classes([AllowAny])
def trending_topics(request):
    topics = Topic.objects.filter(is_trending=True).order_by('-learner_count')[:12]
    return Response(TopicSerializer(topics, many=True).data)

@api_view(['GET'])
@permission_classes([AllowAny])
def search_topics(request):
    q = request.query_params.get('q', '')
    level = request.query_params.get('level', '')
    qs = Topic.objects.select_related('category').all()
    if q:
        from django.db.models import Q
        qs = qs.filter(
            Q(name__icontains=q) | Q(description__icontains=q) |
            Q(category__name__icontains=q) | Q(tags__icontains=q)
        )
    if level:
        qs = qs.filter(level=level)
    return Response(TopicSerializer(qs[:30], many=True).data)
