from pyrogram import Client, filters
from froxt import streamer

@Client.on_message(filters.command("stop"))
async def stop(client, message):
    chat_id = message.chat.id
    await streamer.stop_stream(chat_id)
    await message.reply_text("⏹ Music Stopped")