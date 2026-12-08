from datetime import datetime

from src.tgbot import context_holder


def _time_ago(timestamp: datetime | None, now: datetime) -> str | None:
    if timestamp is None:
        return None

    minutes = max(0, int((now - timestamp).total_seconds() // 60))
    return f"{timestamp:%Y-%m-%d %H:%M:%S} ({minutes} минут назад)"


def get_additional_promt():
    now = datetime.now()
    promt = ""

    last_akane_msg = _time_ago(context_holder.LAST_AKANE_TIME, now)
    last_user_msg = _time_ago(context_holder.LAST_USER_TIME, now)
    current_time = f"{now:%Y-%m-%d %H:%M:%S}"

    if last_akane_msg:
        promt = '\n'.join([promt, f"Ваше последнее сообщение отправлено: {last_akane_msg}"])
    if last_user_msg:
        promt = '\n'.join([promt, f"Последнее сообщение пользователя отправлено: {last_user_msg}"])
    promt = "\n".join([promt, f'Текущее время: {current_time}'])

    return {'role': 'system', 'content': promt}
