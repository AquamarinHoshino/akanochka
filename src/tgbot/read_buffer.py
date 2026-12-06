from telegram import User


class ReadBuffer:
    def __init__(self):
        self.chats: dict[User, bool] = {}
        self.users_queue = []

    def add_read_task(self, user: User):
        self.chats[user] = False
        if user in self.users_queue:
            self.users_queue.remove(user)
        self.users_queue.append(user)



read_buffer = ReadBuffer()
