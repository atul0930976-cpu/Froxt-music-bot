from pyrogram import Client, filters
from player.queue import get_queue
from utils.helpers import format_duration

@Client.on_message(filters.command("queue"))
async def queue(client, message):
    chat_id = message.chat.id
    queue_list = get_queue(chat_id)
    
    if not queue_list:
        return await message.reply_text("📜 Song Queue Empty")
    
    queue_text = "**📜 Current Queue:**\n\n"
    for i, song in enumerate(queue_list, 1):
        duration = format_duration(song.get("duration", 0))
        queue_text += f"{i}. {song['title']} ({duration})\n"
    
    await message.reply_text(queue_text)