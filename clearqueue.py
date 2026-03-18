from pyrogram import Client, filters
from player.queue import clear_queue

@Client.on_message(filters.command("clearqueue"))
async def clearqueue(client, message):
    chat_id = message.chat.id
    clear_queue(chat_id)
    await message.reply_text("🗑 Queue Cleared")