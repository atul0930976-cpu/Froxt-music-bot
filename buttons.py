from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def player_buttons():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("▶ Resume", callback_data="resume"),
            InlineKeyboardButton("⏸ Pause", callback_data="pause"),
            InlineKeyboardButton("🔁 Replay", callback_data="replay")
        ],
        [
            InlineKeyboardButton("⏭ Skip", callback_data="skip"),
            InlineKeyboardButton("⏹ Stop", callback_data="stop")
        ]
    ])