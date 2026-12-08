import logging
import time

from openai import OpenAI

from src import parameters
from src.api.additional_promt import get_additional_promt


log = logging.getLogger(__name__)

CLIENT = OpenAI(
    api_key=parameters.API_KEY,
    base_url="https://api.deepseek.com"
)


def save_call(func, retries=3, cooldown=0.5, *args, **kwargs):
    failed_text = "Attempt #{attempt} to call func {func.__name__} failed: {e}"
    for attempt in range(retries):
        try:
            x = func(*args, **kwargs)
            return x
        except TimeoutError:
            e = "TimeoutError"
            log.warning(failed_text.format(attempt=attempt+1, func=func, e=e))
        except Exception as e:
            log.error(failed_text.format(attempt=attempt+1, func=func, e=e))
            raise e
        time.sleep(cooldown)


def chat_completion(messages: list):
    messages.insert(-1, get_additional_promt())
    response = save_call(CLIENT.chat.completions.create,
        model="deepseek-flash",
        messages=messages,
        stream=False,
        extra_body={"thinking": {"type": "disabled"}}
    )
    messages.pop(-2)
    return response
