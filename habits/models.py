from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

User = get_user_model()


class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='habits')

    # Основные поля
    action = models.CharField(max_length=255, help_text="Я буду [ДЕЙСТВИЕ]")
    location = models.CharField(max_length=255, help_text="в [МЕСТО]")
    time = models.TimeField(help_text="в [ВРЕМЯ]")

    # Логика приятной/полезной привычки
    is_pleasant = models.BooleanField(default=False, help_text="Признак приятной привычки")
    linked_habit = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='linked_to',
        help_text="Связанная привычка (только для полезных, должна быть приятной)"
    )

    # Вознаграждение
    reward = models.CharField(max_length=255, null=True, blank=True, help_text="Чем наградить себя")

    # Технические поля
    periodicity = models.IntegerField(default=1, help_text="Периодичность в днях (мин 1, макс 7)")
    duration_seconds = models.IntegerField(help_text="Время на выполнение в секундах (макс 120)")
    is_public = models.BooleanField(default=False, help_text="Публичность привычки")

    def clean(self):
        # Правило: У приятной привычки не может быть вознаграждения или связанной привычки
        if self.is_pleasant:
            if self.reward:
                raise ValidationError("Приятная привычка не может иметь поля 'вознаграждение'.")
            if self.linked_habit:
                raise ValidationError("Приятная привычка не может иметь связанной привычки.")

        # Правило: Исключить одновременный выбор связанной привычки и вознаграждения
        if self.linked_habit and self.reward:
            raise ValidationError("Нельзя одновременно указать и связанную привычку, и вознаграждение.")

        # Правило: В связанные привычки могут попадать только приятные привычки
        if self.linked_habit and not self.linked_habit.is_pleasant:
            raise ValidationError("Связанная привычка должна иметь признак 'приятная привычка'.")

        # Правило: Время выполнения не больше 120 секунд
        if self.duration_seconds > 120:
            raise ValidationError("Время выполнения не может превышать 120 секунд.")

        # Правило: Нельзя выполнять реже, чем 1 раз в 7 дней
        if self.periodicity < 1 or self.periodicity > 7:
            raise ValidationError("Периодичность должна быть от 1 до 7 дней.")

    def save(self, *args, **kwargs):
        self.full_clean()  # Вызываем валидацию перед сохранением
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.action} ({'Приятная' if self.is_pleasant else 'Полезная'})"

