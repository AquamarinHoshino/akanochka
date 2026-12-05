import asyncio
import logging
import time

from httpx import ConnectError
from telegram.error import TimedOut
from telegram.ext import CallbackContext


log = logging.getLogger(__name__)


def save_call(func, retries=3, cooldown=1, *args, **kwargs):
    failed_text = "Attempt #{attempt} to call func {func.__name__} failed: {e}"
    for attempt in range(retries):
        try:
            x = func(*args, **kwargs)
            return x
        except TimeoutError, TimedOut, ConnectError:
            e = "TimeoutError"
            log.warning(failed_text.format(attempt=attempt+1, func=func, e=e))
        except Exception as e:
            log.error(failed_text.format(attempt=attempt+1, func=func, e=e))
            break
        time.sleep(cooldown)


async def await_save_call(func, retries=3, cooldown=1, *args, **kwargs):
    failed_text = "Attempt #{attempt} to call func {func.__name__} failed: {e}"
    for attempt in range(retries):
        try:
            x = await func(*args, **kwargs)
            return x
        except TimeoutError, TimedOut, ConnectError:
            e = "TimeoutError"
            log.warning(failed_text.format(attempt=attempt+1, func=func, e=e))
        except Exception as e:
            log.error(failed_text.format(attempt=attempt+1, func=func, e=e))
            break
        await asyncio.sleep(cooldown)


def send_message(chat_id, context: CallbackContext):
    pass
