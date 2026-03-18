from pyrogram import Client, filters
from utils.youtube import search_song
from utils.buttons import player_buttons
from utils.helpers import format_duration
from player.stream import StreamManager
from player.queue import add_song, get_queue
from froxt import vc

streamer = StreamManager(vc)

@Client.on_message(filters.command("play"))
async def play(client, message):
    query = " ".join(message.command[1:])
    chat_id = message.chat.id

    if not query:
        return await message.reply_text("❗ Use: /play <song name>")

    # Search YouTube
    song = search_song(query)

    # Add song to queue
    add_song(chat_id, song)

    # Start streaming if first song in queue
    if len(get_queue(chat_id)) == 1:
        await streamer.start_stream(chat_id, song["audio"])

    title = song["title"]
    duration = format_duration(song["duration"])
    url = song["url"]

    await message.reply_text(
f"""
➲ **Started Streaming**

‣ **Title:** [{title}]({url})
‣ **Duration:** {duration} minutes
‣ **Requested by:** {message.from_user.mention}
""",
        reply_markup=player_buttons(),
        disable_web_page_preview=True
    )