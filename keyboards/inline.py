from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


UZ_EN = "🇺🇿 Uzbek → English 🇬🇧"
EN_UZ = "🇬🇧 English → Uzbek 🇺🇿"


def direction_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=UZ_EN)],
            [KeyboardButton(text=EN_UZ)],
        ],
        resize_keyboard=True,
    )
