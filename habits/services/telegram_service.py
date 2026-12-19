import requests
from django.conf import settings


def send_telegram_message(chat_id: str, text: str) -> dict:
    """Сервисная функция: отправляет сообщение в Telegram."""
    response = requests.post(
        f'{settings.TELEGRAM_API_URL}/sendMessage',
        data={'chat_id': chat_id, 'text': text},
        timeout=10,
    )
    return response.json()


def get_telegram_updates() -> dict:
    """Возвращает входящие сообщения боту — для получения chat_id."""
    response = requests.get(f'{settings.TELEGRAM_API_URL}/getUpdates', timeout=10)
    return response.json()
