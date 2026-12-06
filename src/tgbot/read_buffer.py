from telegram import User


class ReadBuffer:
    def __init__(self):
        self.chats: dict[User, bool] = {}

    def add_read_task(self, user: User):
        self.chats[user] = False


read_buffer = ReadBuffer()
