from django.urls import path
from . import views
urlpatterns = [
    path('dashboard/', views.dashboard),
    path('enroll/', views.enroll_roadmap),
    path('mark-step/', views.mark_step),
    path('roadmap/<int:roadmap_id>/', views.roadmap_progress),
]
