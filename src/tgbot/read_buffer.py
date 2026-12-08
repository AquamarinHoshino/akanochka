import asyncio

from telegram import User


class ReadBuffer:
    def __init__(self):
        self.chats: dict[User, bool] = {}
        self.message_buffer: dict[int, list] = {}
        self.message_events: dict[int, asyncio.Event] = {}
        self.users_queue = []

    def add_read_task(self, user: User, message: list):
        self.chats[user] = False
        self.message_buffer.setdefault(user.id, [])
        self.message_buffer[user.id].append(message)
        self.message_events.setdefault(user.id, asyncio.Event()).set()
        if user in self.users_queue:
            self.users_queue.remove(user)
        self.users_queue.append(user)



read_buffer = ReadBuffer()
