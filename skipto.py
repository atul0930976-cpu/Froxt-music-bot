from pyrogram import Client, filters
from player.queue import get_queue
from froxt import vc

@Client.on_message(filters.command("skipto"))
async def skipto(client, message):
    chat_id = message.chat.id
    try:
        index = int(message.command[1]) - 1
        queue = get_queue(chat_id)
        if 0 <= index < len(queue):
            next_audio = queue.pop(index)
            await vc.change_stream(chat_id, next_audio)
            await message.reply_text(f"⏭ Skipped to song {index+1}")
        else:
            await message.reply_text("❌ Invalid queue position")
    except (IndexError, ValueError):
        await message.reply_text("❗ Use: /skipto <queue number>")