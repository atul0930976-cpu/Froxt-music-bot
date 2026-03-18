from youtubesearchpython import VideosSearch
import yt_dlp

def search_song(query):
    try:
        results = VideosSearch(query, limit=1).result()["result"][0]
        
        # Get direct audio URL
        ydl_opts = {
            'format': 'bestaudio/best',
            'quiet': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(results["link"], download=False)
            audio_url = info['url']
        
        return {
            "title": results["title"],
            "url": results["link"],
            "duration": results.get("duration", 180),
            "audio": audio_url
        }
    except Exception as e:
        print(f"Search error: {e}")
        return {
            "title": query,
            "url": "",
            "duration": 180,
            "audio": query
        }