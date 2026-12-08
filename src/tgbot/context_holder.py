from datetime import datetime

from telegram.ext import CallbackContext, Application

from src import parameters


LAST_AKANE_TIME: datetime | None = None
LAST_USER_TIME: datetime | None = None


def load_context(context: CallbackContext):
    if 'messages' not in context.user_data:
        context.user_data['messages'] = [{"role": "system", "content": parameters.ASSETS["promt.md"]}]
    messages: list = context.user_data['messages']
    return messages


def load_context_by_id(application: Application, user_id: int):
    if 'messages' not in application.user_data[user_id]:
        application.user_data[user_id]['messages'] = [{"role": "system", "content": parameters.ASSETS["promt.md"]}]
    messages: list = application.user_data[user_id]['messages']
    return messages


def update_context(new_messages, context: CallbackContext):
    context.user_data['messages'] = new_messages


def update_context_by_id(new_messages, application: Application, user_id: int):
    application.user_data[user_id]['messages'] = new_messages
