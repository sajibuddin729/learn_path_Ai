from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['email','username','learning_level','streak_days']
    fieldsets = UserAdmin.fieldsets + ((None, {'fields': ('bio','preferred_language','learning_level','daily_goal_minutes','streak_days')}),)
