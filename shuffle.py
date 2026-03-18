from pyrogram import Client, filters
from player.queue import get_queue
import random

@Client.on_message(filters.command("shuffle"))
async def shuffle(client, message):
    chat_id = message.chat.id
    queue = get_queue(chat_id)
    if len(queue) > 1:
        random.shuffle(queue)
        await message.reply_text("🔀 Queue Shuffled")
    else:
        await message.reply_text("❌ Not enough songs to shuffle")