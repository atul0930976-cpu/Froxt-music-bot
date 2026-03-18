from pyrogram import Client, filters
from froxt import vc

@Client.on_message(filters.command("resume"))
async def resume(client, message):
    chat_id = message.chat.id
    await vc.resume_stream(chat_id)
    await message.reply_text("▶ Music Resumed")