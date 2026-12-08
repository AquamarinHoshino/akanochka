import asyncio
import os
import json
import logging
import datetime as dt
from pathlib import Path
from dotenv import load_dotenv

from telegram.ext import PicklePersistence, Application, CommandHandler, filters, MessageHandler

from src import parameters
from src.tgbot.helper import save_call


log = logging.getLogger(__name__)

ROOT = Path(__file__).parent.parent
LOGS_PATH = ROOT / 'logs'
PARAMETERS_PATH = ROOT / "parameters.json"
PERSISTENCE_PATH = ROOT / "persistence.pickle"

LOGGING_MODS = {
    "NO_FILE_LOG": 0,
    "FILE_INFO_LOG": 1,
    "FILE_DEBUG_LOG": 2
}


def setup_logging(file_mode: int = LOGGING_MODS["FILE_INFO_LOG"]):
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S"
    ))

    logger.addHandler(console)

    if file_mode != LOGGING_MODS["NO_FILE_LOG"]:
        if not os.path.isdir(LOGS_PATH):
            os.mkdir(LOGS_PATH)
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s (%(filename)s:%(lineno)d): %(message)s"
        )
        from logging.handlers import RotatingFileHandler

        if file_mode == LOGGING_MODS["FILE_INFO_LOG"]:

            file_info = RotatingFileHandler(
                os.path.join(LOGS_PATH, f"INFO-{str(dt.datetime.today()).replace(" ", '_').replace(":", '-')}.log"),
                maxBytes=5 * 1024 * 1024, backupCount=1, encoding="utf-8"
            )
            file_info.setLevel(logging.INFO)
            file_info.setFormatter(formatter)
            logger.addHandler(file_info)

        else:
            file_debug = RotatingFileHandler(
                os.path.join(LOGS_PATH, f"DEBUG-{str(dt.datetime.today()).replace(" ", '_').replace(":", '-')}.log"),
                maxBytes=5 * 1024 * 1024, backupCount=1, encoding="utf-8"
            )
            file_debug.setLevel(logging.DEBUG)
            file_debug.setFormatter(formatter)
            logger.addHandler(file_debug)


def start(bot_token):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    persistence = PicklePersistence(filepath=PERSISTENCE_PATH)

    from src.tgbot.online_handler import post_init

    bot = (
        Application.builder()
        .token(bot_token)
        .persistence(persistence)
        .post_init(post_init)
        .build()
    )

    from src.tgbot import command_handlers, message_handler

    bot.add_handler(CommandHandler("start", command_handlers.start_handler), group=-1)
    bot.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, message_handler.message_handler), group=0)

    bot.run_polling()


def main():
    load_dotenv(dotenv_path=ROOT / ".env")

    bot_token = os.getenv('BOT_TOKEN')
    api_key = os.getenv('API_KEY')
    papik_id = os.getenv('PAPIK_ID')

    with open(PARAMETERS_PATH) as json_file:
        parameters_json = json.load(json_file)

    setup_logging(parameters_json["LOGGING_MODE"])
    parameters.init(api_key, papik_id, parameters_json)

    save_call(start, bot_token=bot_token)


if __name__ == "__main__":
    main()
