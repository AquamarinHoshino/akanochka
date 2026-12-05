from telegram import Message


def check_type(message: Message) -> str:
    if message.text:
        return 'text'
    elif message.photo:
        return 'photo'
    elif message.sticker:
        return 'sticker'
    elif message.video:
        return 'video'
    elif message.animation:
        return 'animation'
    elif message.voice:
        return 'voice'
    elif message.audio:
        return 'audio'
    elif message.document:
        return 'document'
    elif message.video_note:
        return 'video_note'
    elif message.contact:
        return 'contact'
    elif message.location:
        return 'location'
    elif message.poll:
        return 'poll'
    elif message.venue:
        return 'venue'
    elif message.dice:
        return 'dice'
    else:
        return 'unknown'
