from django.urls import path
from . import views
urlpatterns = [
    path('', views.TopicListView.as_view()),
    path('categories/', views.CategoryListView.as_view()),
    path('trending/', views.trending_topics),
    path('search/', views.search_topics),
    path('<slug:slug>/', views.TopicDetailView.as_view()),
]
