import asyncio
import logging
import random

from telegram import Update
from telegram.ext import (CallbackContext)

from src import parameters
from src.api import chat_completion
from src.tgbot import helper
from src.tgbot.media_handler import check_type


log = logging.getLogger(__name__)

MSG_COOLDOWN_MIN = 1
MSG_COOLDOWN_MAX = 5


def state_check(user_id: int):
    return parameters.BOT_STATE != parameters.BOT_STATES["PAPIK_ONLY"] or str(user_id) == parameters.PAPIK_ID


def load_context(context: CallbackContext):
    if 'messages' not in context.user_data:
        context.user_data['messages'] = [{"role": "system", "content": parameters.ASSETS["promt.md"]}]
    messages: list = context.user_data['messages']
    return messages


def update_context(new_messages, context: CallbackContext):
    context.user_data['messages'] = new_messages


async def message_handler(update: Update, context: CallbackContext) -> None:
    check = state_check(update.effective_user.id)
    if not check:
        log.info(f'{update.effective_user.name}:{update.effective_user.id} -> Akane [STATE_CHECK]: {check}')
        return

    messages = load_context(context)
    message = update.effective_message
    message_type = check_type(message)
    if message_type == 'text':
        messages.append({"role": "user", "content": message.text})
    else:
        log.warning(f'{update.effective_user.name}:{update.effective_user.id} -> Akane [EMPTY]: {message_type}')
        messages.append({"role": "system", "content": f"Пользователь отправил некорректное или пустое сообщение: message_type = {message_type}). Ты пока не умеешь работать с данным типом сообщений"})


    log.info(f'{update.effective_user.name}:{update.effective_user.id} -> Akane: {message.text}')

    try:
        response = chat_completion.chat_completion(messages)
    except Exception as e:
        log.warning(f'{update.effective_user.name}:{update.effective_user.id} -> Akane [ERROR]: {e}')
        await update.effective_chat.send_message(f"[ERROR]: {e}")
        return

    messages.append(response.choices[0].message)
    for msg in response.choices[0].message.content.split('\n'):
        log.info(
            f'Akane -> {update.effective_user.name}:{update.effective_user.id}: {msg}')
        try:
            await helper.await_save_call(update.effective_chat.send_message, text=msg)
            await asyncio.sleep(random.randint(MSG_COOLDOWN_MIN, MSG_COOLDOWN_MAX))
        except Exception as e:
            log.warning(f'{update.effective_user.name}:{update.effective_user.id} -> Akane\t[ERROR]: {e}')

    update_context(messages, context)
