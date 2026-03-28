from django.urls import path
from . import views
urlpatterns = [
    path('chat/', views.chat),
    path('notes/', views.generate_notes_api),
    path('explain/', views.explain),
    path('history/<str:session_key>/', views.chat_history),
    path('doc-url/', views.get_doc_url_api),
]
