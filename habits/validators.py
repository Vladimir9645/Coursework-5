from django.core.exceptions import ValidationError

MAX_EXECUTION_TIME = 120   # секунд
MAX_PERIODICITY = 7        # дней


def validate_no_reward_and_related_habit(habit):
    """Нельзя одновременно вознаграждение и связанную привычку."""
    if habit.reward and habit.related_habit:
        raise ValidationError(
            'Нельзя одновременно указывать вознаграждение и связанную привычку.'
        )


def validate_execution_time(habit):
    """Время выполнения — не больше 120 секунд."""
    if habit.execution_time > MAX_EXECUTION_TIME:
        raise ValidationError(
            f'Время выполнения не может превышать {MAX_EXECUTION_TIME} секунд.'
        )


def validate_related_habit_is_pleasant(habit):
    """В связанные можно указывать только приятные привычки."""
    if habit.related_habit and not habit.related_habit.is_pleasant:
        raise ValidationError(
            'В связанные привычки можно указывать только приятные привычки.'
        )


def validate_pleasant_habit_is_pure(habit):
    """У приятной привычки не может быть вознаграждения или связанной."""
    if habit.is_pleasant and (habit.reward or habit.related_habit):
        raise ValidationError(
            'У приятной привычки не может быть вознаграждения или связанной привычки.'
        )


def validate_periodicity(habit):
    """Нельзя выполнять реже, чем раз в 7 дней."""
    if habit.periodicity < 1 or habit.periodicity > MAX_PERIODICITY:
        raise ValidationError(
            f'Привычку нельзя выполнять реже, чем раз в {MAX_PERIODICITY} дней.'
        )


def run_habit_validators(habit):
    """Все проверки разом — вызывается из сериализатора."""
    validate_no_reward_and_related_habit(habit)
    validate_execution_time(habit)
    validate_related_habit_is_pleasant(habit)
    validate_pleasant_habit_is_pure(habit)
    validate_periodicity(habit)
