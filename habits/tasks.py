import os
import requests
from celery import shared_task
from .models import Habit


@shared_task
def send_telegram_reminder(chat_id, message_text):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        return "No token"

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": message_text
    }
    try:
        response = requests.post(url, json=data)
        return response.json()
    except Exception as e:
        return str(e)


@shared_task
def check_habits_for_reminders():
    """
    Задача для Celery Beat.
    Здесь должна быть логика: найти привычки, время которых наступило, и вызвать send_telegram_reminder.
    """
    # Псевдокод логики:
    # from datetime import datetime
    # now = datetime.now().time()
    # habits = Habit.objects.filter(time__lte=now, ...)
    # for habit in habits:
    #     send_telegram_reminder.delay(habit.user.chat_id, f"Пора делать: {habit.action}")
    return "Checked habits"


