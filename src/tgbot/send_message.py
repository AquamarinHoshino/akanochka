import asyncio
import logging
import random

from telegram import User
from telegram.ext import Application

from src.api import chat_completion
from src.tgbot import helper
from src.tgbot.context_manager import load_context_by_id, update_context_by_id

log = logging.getLogger(__name__)

MSG_COOLDOWN_MIN = 1
MSG_COOLDOWN_MAX = 5


async def send_message(application: Application, user: User):

    messages = load_context_by_id(application, user.id)

    try:
        response = await asyncio.to_thread(chat_completion.chat_completion, messages)
    except Exception as e:
        log.warning(f'{user.name}:{user.id} -> Akane [ERROR]: {e}')
        await helper.await_save_call(user.send_message, text=f"[ERROR]: {e}")
        return

    messages.append(response.choices[0].message)
    for msg in response.choices[0].message.content.split('\n'):
        log.info(
            f'Akane -> {user.name}:{user.id}: {msg}')
        try:
            await helper.await_save_call(user.send_message, text=msg)
            await asyncio.sleep(random.randint(MSG_COOLDOWN_MIN, MSG_COOLDOWN_MAX))
        except Exception as e:
            log.warning(f'{user.name}:{user.id} -> Akane\t[ERROR]: {e}')

    log.info(messages)
    update_context_by_id(messages, application, user.id)
