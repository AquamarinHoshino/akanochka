import logging

from telegram import Update
from telegram.ext import (CallbackContext)

from src import parameters
from src.tgbot.context_manager import load_context, update_context
from src.tgbot.media_handler import check_type
from src.tgbot.read_buffer import read_buffer

log = logging.getLogger(__name__)


def state_check(user_id: int):
    if parameters.BOT_STATE == parameters.BOT_STATES.get('PAPIK_ONLY'):
        return str(user_id) == parameters.PAPIK_ID
    elif parameters.BOT_STATE == parameters.BOT_STATES.get('AUTHORIZED_ONLY'):
        return user_id in parameters.AUTHORIZED_USERS
    else:
        return True

async def message_handler(update: Update, context: CallbackContext) -> None:
    check = state_check(update.effective_user.id)
    if not check:
        log.info(f'{update.effective_user.name}:{update.effective_user.id} -> Akane [STATE_CHECK]: {check}')
        return

    read_buffer.add_read_task(update.effective_user)

    messages = load_context(context=context)
    message = update.effective_message
    message_type = check_type(message)

    if message_type == 'text':
        text = {"role": "user", "content": message.text}
    else:
        log.warning(f'{update.effective_user.name}:{update.effective_user.id} -> Akane [UNKNOWN_DATA]: {message_type}')
        text = {"role": "system", "content": f"Пользователь отправил некорректное сообщение: message_type = {message_type}). Ты пока не умеешь работать с данным типом сообщений"}

    messages.append(text)
    log.info(f'{update.effective_user.name}:{update.effective_user.id} -> Akane: {message.text}')
    update_context(messages, context)


