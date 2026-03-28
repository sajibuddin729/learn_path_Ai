from django.urls import path
from . import views
urlpatterns = [
    path('generate/', views.generate_roadmap),
    path('<slug:topic_slug>/', views.get_roadmap),
    path('step/<int:step_id>/', views.get_step),
]
