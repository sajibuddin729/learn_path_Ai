from django.contrib import admin
from .models import Category, Topic
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name','slug','icon']
    prepopulated_fields = {'slug': ('name',)}
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['name','category','level','learner_count','is_trending']
    list_filter = ['category','level','is_trending']
    search_fields = ['name','description']
    prepopulated_fields = {'slug': ('name',)}
