from pyrogram import Client, filters
from player.queue import get_queue
from froxt import vc, streamer

@Client.on_message(filters.command("skip"))
async def skip(client, message):
    chat_id = message.chat.id
    queue = get_queue(chat_id)
    
    if queue:
        next_audio = queue.pop(0)
        await vc.change_stream(chat_id, next_audio)
        await message.reply_text("⏭ Skipping Current Song...")
    else:
        await streamer.stop_stream(chat_id)
        await message.reply_text("⏹ No more songs in queue")