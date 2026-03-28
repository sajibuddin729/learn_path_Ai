from django.urls import path
from . import views
urlpatterns = [
    path('step/<int:step_id>/', views.get_videos_for_step),
    path('search/', views.search_videos_api),
    path('lesson/', views.get_lesson_videos_api),
    path('resources/', views.get_lesson_resources),
    path('wikipedia/', views.get_wikipedia_api),
    path('explanation/', views.get_explanation_api),
    path('external-links/', views.get_external_links_api),
]
