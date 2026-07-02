from aiogram.enums import ContentType
from aiogram.filters import BaseFilter
from aiogram.types import Message


class TextOnly(BaseFilter):
    async def __call__(self, message: Message) -> bool:
        return message.content_type == ContentType.TEXT
