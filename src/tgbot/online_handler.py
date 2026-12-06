import asyncio
import logging
import random

from telegram.ext import Application

from src.tgbot.read_buffer import read_buffer
from src.tgbot.send_message import send_message


log = logging.getLogger(__name__)

ONLINE_COOLDOWN_MIN = 20
ONLINE_COOLDOWN_MAX = 40

READING_COOLDOWN_MIN = 3
READING_COOLDOWN_MAX = 7

WAITING_COOLDOWN_MIN = 8
WAITING_COOLDOWN_MAX = 18


async def post_init(application: Application):
    application.create_task(online_handler(application))


async def online_handler(application: Application):
    while True:
        cooldown = random.uniform(ONLINE_COOLDOWN_MIN, ONLINE_COOLDOWN_MAX)
        log.info(f"Akane offline, wait {cooldown}")
        await asyncio.sleep(cooldown)
        log.info("Akane online")
        keys = [key for key in read_buffer.chats.keys()]
        for user in keys:
            while not read_buffer.chats[user]:
                read_buffer.chats[user] = True
                await asyncio.sleep(random.uniform(READING_COOLDOWN_MIN, READING_COOLDOWN_MAX))
                await send_message(application, user)
                await asyncio.sleep(random.uniform(WAITING_COOLDOWN_MIN, WAITING_COOLDOWN_MAX))
