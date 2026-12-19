from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Habit
from .serializers import HabitSerializer

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешение на редактирование объекта только его владельцу.
    """
    def has_object_permission(self, request, view, obj):
        # Разрешения на чтение (GET, HEAD, OPTIONS) всегда разрешены
        if request.method in permissions.SAFE_METHODS:
            return True
        # Разрешения на запись (PUT, PATCH, DELETE) только владельцу
        return obj.user == request.user

class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            # Если пользователь авторизован, он видит свои + все публичные
            return Habit.objects.filter(
                models.Q(user=user) | models.Q(is_public=True)
            )
        # Если гость - только публичные
        return Habit.objects.filter(is_public=True)

    def perform_create(self, serializer):
        # Автоматически привязываем привычку к текущему пользователю
        serializer.save(user=self.request.user)
