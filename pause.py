from pyrogram import Client, filters
from froxt import vc

@Client.on_message(filters.command("pause"))
async def pause(client, message):
    chat_id = message.chat.id
    await vc.pause_stream(chat_id)
    await message.reply_text("⏸ Music Paused")