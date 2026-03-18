from pyrogram import Client, filters
from pyrogram.types import CallbackQuery
from pytgcalls import PyTgCalls
from config import API_ID, API_HASH, BOT_TOKEN, SESSION

from player.stream import StreamManager
from player.queue import get_queue, clear_queue
from utils.buttons import player_buttons

# Telegram Client
app = Client(
    SESSION,
    api_id=35384207,
    api_hash=09c4bc9de62a417ccdd0c69b33912515,
    bot_token=8476307526:AAGg5ue98ZhfzFX4Mb80slCvFzMOF42fpdo
)

# Voice Chat Client
vc = PyTgCalls(app)
streamer = StreamManager(vc)

# Import Commands
import commands.start
import commands.play
import commands.pause
import commands.resume
import commands.skip
import commands.stop
import commands.queue
import commands.clearqueue
import commands.shuffle
import commands.skipto
import commands.volume
import commands.np
import commands.lyrics
import commands.playlist

print("🎧 Froxt Music Bot Started Successfully")

# Callback Query Handler
@app.on_callback_query()
async def button_callback(client, cb: CallbackQuery):
    chat_id = cb.message.chat.id
    data = cb.data

    if data == "pause":
        await vc.pause_stream(chat_id)
        await cb.answer("⏸ Music Paused")

    elif data == "resume":
        await vc.resume_stream(chat_id)
        await cb.answer("▶ Music Resumed")

    elif data == "skip":
        queue = get_queue(chat_id)
        if queue:
            next_audio = queue.pop(0)
            await vc.change_stream(chat_id, next_audio)
            await cb.answer("⏭ Skipped to next song")
        else:
            await streamer.stop_stream(chat_id)
            await cb.answer("⏹ No more songs")

    elif data == "stop":
        await streamer.stop_stream(chat_id)
        await cb.answer("⏹ Music Stopped")

    elif data == "replay":
        current_audio = streamer.current.get(chat_id)
        if current_audio:
            await vc.change_stream(chat_id, current_audio)
            await cb.answer("🔁 Replay Current Song")

# Start Bot
app.start()
vc.start()
app.idle()