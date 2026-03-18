from pyrogram import Client, filters

@Client.on_message(filters.command("playlist"))
async def playlist(client, message):
    await message.reply_text("Playlist support coming soon!")