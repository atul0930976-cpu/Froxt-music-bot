from pyrogram import Client, filters

@Client.on_message(filters.command("start"))
async def start(client, message):

    await message.reply_text(
"""
🎧 **Welcome to Froxt Music Bot**

Commands:

/play <song name>
/pause
/resume
/skip
/stop
/queue
"""
)