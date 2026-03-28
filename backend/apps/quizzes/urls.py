from django.urls import path
from . import views
urlpatterns = [
    path('step/<int:step_id>/', views.get_quiz),
    path('step/<int:step_id>/submit/', views.submit_quiz),
]
