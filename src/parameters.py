from pathlib import Path


BOT_STATES = {
    'ONLINE': 0,
    'PAPIK_ONLY': 1,
    'AUTHORIZED_ONLY': 2,
}
AUTHORIZED_USERS: list[int] = []
API_KEY = None
PAPIK_ID = None
BOT_STATE = None
ASSETS = {}


def init(api_key, papik_id, parameters_json):
    global API_KEY, PAPIK_ID, BOT_STATE, ASSETS, AUTHORIZED_USERS

    API_KEY = api_key
    PAPIK_ID = papik_id
    BOT_STATE = BOT_STATES[parameters_json['BOT_STATE']]
    AUTHORIZED_USERS = parameters_json['AUTHORIZED_USERS']

    assets_path = Path(parameters_json['ASSETS'])
    for item in assets_path.rglob("*"):
        if item.is_file():
            if item.name in ASSETS:
                raise FileExistsError()
            ASSETS[item.name] = item.read_text(encoding="utf-8")
