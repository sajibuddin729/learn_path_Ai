from django.contrib import admin
from .models import Roadmap, RoadmapStep, PracticeTask
class StepInline(admin.TabularInline):
    model = RoadmapStep
    extra = 0
@admin.register(Roadmap)
class RoadmapAdmin(admin.ModelAdmin):
    list_display = ['topic_name','level','total_steps','estimated_hours']
    inlines = [StepInline]
@admin.register(RoadmapStep)
class StepAdmin(admin.ModelAdmin):
    list_display = ['roadmap','order','title','difficulty','estimated_minutes']
