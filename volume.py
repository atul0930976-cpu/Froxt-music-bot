from pyrogram import Client, filters
from froxt import vc

@Client.on_message(filters.command("volume"))
async def volume(client, message):
    chat_id = message.chat.id
    try:
        vol = int(message.command[1])
        # Volume range 0-200
        if 0 <= vol <= 200:
            await vc.change_volume_call(chat_id, vol)
            await message.reply_text(f"🔊 Volume set to {vol}%")
        else:
            await message.reply_text("❗ Volume must be between 0-200")
    except (IndexError, ValueError):
        await message.reply_text("❗ Use: /volume <number 0-200>")