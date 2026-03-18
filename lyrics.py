from pyrogram import Client, filters
import requests

@Client.on_message(filters.command("lyrics"))
async def lyrics(client, message):
    query = " ".join(message.command[1:])
    if not query:
        return await message.reply_text("❗ Use: /lyrics <song name>")
    
    try:
        # Format for API: artist/song
        # This is simplified - you'd need proper formatting
        res = requests.get(f"https://api.lyrics.ovh/v1/{query.replace(' ', '/')}")
        if res.status_code == 200:
            data = res.json()
            lyrics = data.get("lyrics", "Lyrics not found")
            # Truncate if too long
            if len(lyrics) > 4000:
                lyrics = lyrics[:4000] + "..."
            await message.reply_text(f"**📜 Lyrics for {query}:**\n\n{lyrics}")
        else:
            await message.reply_text("❌ Lyrics not found")
    except Exception as e:
        await message.reply_text(f"❌ Error: {str(e)}")