import asyncio
import logging

from deep_translator import GoogleTranslator

logger = logging.getLogger(__name__)


class TranslationError(Exception):
    pass


class TranslatorService:
    async def translate(self, text: str, source: str, target: str) -> str:
        try:
            translator = GoogleTranslator(source=source, target=target)
            result = await asyncio.to_thread(translator.translate, text)
            return result
        except Exception as e:
            logger.error("Translation failed: %s", e)
            raise TranslationError(str(e)) from e

