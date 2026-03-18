from pyrogram import Client, filters
from froxt import streamer

@Client.on_message(filters.command("np"))
async def now_playing(client, message):
    chat_id = message.chat.id
    current = streamer.current.get(chat_id)
    if current:
        await message.reply_text(f"🎵 Now Playing: {current}")
    else:
        await message.reply_text("❌ No song is playing right now")