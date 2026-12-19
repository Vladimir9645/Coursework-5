from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'telegram_chat_id', 'is_staff')
    search_fields = ('email', 'username')
