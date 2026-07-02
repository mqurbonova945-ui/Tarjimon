import logging
import os
import tempfile

import edge_tts

logger = logging.getLogger(__name__)

# Microsoft Edge TTS ovozlari
VOICE_MAP = {
    "uz": "uz-UZ-MadinaNeural",
    "en": "en-US-JennyNeural",
}


class TTSService:
    """Text-to-Speech service using Microsoft Edge TTS."""

    async def generate_audio(self, text: str, lang: str) -> str | None:
        """Generate audio file from text and return the file path."""
        voice = VOICE_MAP.get(lang, "en-US-JennyNeural")
        try:
            path = os.path.join(tempfile.gettempdir(), f"tts_{id(text)}_{lang}.mp3")
            communicate = edge_tts.Communicate(text=text, voice=voice)
            await communicate.save(path)
            return path
        except Exception as e:
            logger.error("TTS failed: %s", e)
            return None
