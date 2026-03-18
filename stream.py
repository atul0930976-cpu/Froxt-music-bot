from pytgcalls.types.input_stream import AudioPiped, AudioVideoPiped
from pytgcalls.exceptions import NoActiveGroupCall
from player.queue import get_queue, clear_queue
import asyncio

class StreamManager:
    def __init__(self, vc):
        self.vc = vc
        self.current = {}
        self.is_playing = {}

    async def start_stream(self, chat_id, audio_url):
        try:
            # Check if already in call
            if chat_id in self.is_playing and self.is_playing[chat_id]:
                # Just add to queue, don't start new stream
                return
            
            await self.vc.join_group_call(
                chat_id, 
                AudioPiped(audio_url)
            )
            self.current[chat_id] = audio_url
            self.is_playing[chat_id] = True
            asyncio.create_task(self._auto_next(chat_id))
        except NoActiveGroupCall:
            print("❌ No active voice chat. Please start a voice chat first.")
        except Exception as e:
            print(f"Stream error: {e}")

    async def _auto_next(self, chat_id):
        queue = get_queue(chat_id)
        while queue and self.is_playing.get(chat_id, False):
            await asyncio.sleep(3)  # Small delay
            
            # Check if current song finished (you'd need actual duration tracking)
            # For now, we'll just wait for manual skip
            
            # This is a simplified version - in production you'd track song duration
            queue = get_queue(chat_id)

    async def stop_stream(self, chat_id):
        try:
            await self.vc.leave_group_call(chat_id)
            if chat_id in self.current:
                del self.current[chat_id]
            self.is_playing[chat_id] = False
            clear_queue(chat_id)
        except Exception as e:
            print(f"Stop error: {e}")