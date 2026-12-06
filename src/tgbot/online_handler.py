import asyncio
import logging
import random

from telegram import User
from telegram.ext import Application

from src.tgbot.read_buffer import read_buffer
from src.tgbot.send_message import send_message


log = logging.getLogger(__name__)

ONLINE_COOLDOWN_MIN = 20
ONLINE_COOLDOWN_MAX = 40

READING_COOLDOWN_MIN = 2
READING_COOLDOWN_MAX = 5

WAITING_COOLDOWN_MIN = 4
WAITING_COOLDOWN_MAX = 11
QUEUE_POLL_INTERVAL = 0.1


async def post_init(application: Application):
    application.create_task(online_handler(application))


async def online_handler(application: Application):
    while True:
        cooldown = random.uniform(ONLINE_COOLDOWN_MIN, ONLINE_COOLDOWN_MAX)
        log.info(f"Akane offline, wait {cooldown}")
        await asyncio.sleep(cooldown)
        log.info("Akane online")
        users_attention: dict[int, asyncio.Task] = {}

        while True:
            for user in list(read_buffer.users_queue):
                task = users_attention.get(user.id)
                if task is None or task.done():
                    if not read_buffer.chats.get(user, True):
                        users_attention[user.id] = asyncio.create_task(
                            chat_attention(application, user)
                        )
                if user in read_buffer.users_queue:
                    read_buffer.users_queue.remove(user)

            active = [task for task in users_attention.values() if not task.done()]
            has_pending = any(not handled for handled in read_buffer.chats.values())
            if not active and not has_pending and not read_buffer.users_queue:
                break

            await asyncio.sleep(QUEUE_POLL_INTERVAL)


async def chat_attention(application: Application, user: User):
    answered = False
    while not read_buffer.chats[user]:
        log.info("Akane reading chat with {name}:{id}".format(name=user.name, id=user.id))
        read_buffer.chats[user] = True
        answered = True
        await asyncio.sleep(random.uniform(READING_COOLDOWN_MIN, READING_COOLDOWN_MAX))
        if not read_buffer.chats[user]:
            continue
        await send_message(application, user)
        await asyncio.sleep(random.uniform(WAITING_COOLDOWN_MIN, WAITING_COOLDOWN_MAX))
    if answered:
        log.info("Akane left chat with {name}:{id}".format(name=user.name, id=user.id))
