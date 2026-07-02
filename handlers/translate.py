import logging
import os

from aiogram import Router, types
from aiogram.enums import ContentType
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile

from keyboards.inline import direction_keyboard, UZ_EN, EN_UZ
from services.translator import TranslatorService, TranslationError
from services.tts import TTSService
from states.translate import TranslateState

logger = logging.getLogger(__name__)
router = Router()
translator = TranslatorService()
tts = TTSService()

DIRECTION_MAP = {
    UZ_EN: ("uz", "en"),
    EN_UZ: ("en", "uz"),
}


@router.message(TranslateState.choosing_direction, lambda m: m.text in (UZ_EN, EN_UZ))
async def choose_direction(message: types.Message, state: FSMContext) -> None:
    direction = message.text
    await state.update_data(direction=direction)
    await state.set_state(TranslateState.ready_to_translate)

    source, target = DIRECTION_MAP[direction]
    labels = {"uz": "🇺🇿 Uzbek", "en": "🇬🇧 English"}
    await message.answer(
        f"✅ Direction set: {labels[source]} → {labels[target]}\n\nSend me any text to translate.",
        reply_markup=direction_keyboard(),
    )


@router.message(TranslateState.ready_to_translate, lambda m: m.text in (UZ_EN, EN_UZ))
async def switch_direction(message: types.Message, state: FSMContext) -> None:
    direction = message.text
    await state.update_data(direction=direction)

    source, target = DIRECTION_MAP[direction]
    labels = {"uz": "🇺🇿 Uzbek", "en": "🇬🇧 English"}
    await message.answer(
        f"✅ Direction changed: {labels[source]} → {labels[target]}\n\nSend me any text to translate.",
        reply_markup=direction_keyboard(),
    )


@router.message(TranslateState.ready_to_translate)
async def translate_text(message: types.Message, state: FSMContext) -> None:
    if message.content_type != ContentType.TEXT:
        await message.answer("❌ I can translate only text messages.")
        return

    data = await state.get_data()
    direction = data.get("direction")
    if not direction:
        await state.set_state(TranslateState.choosing_direction)
        await message.answer(
            "Please choose a direction first:",
            reply_markup=direction_keyboard(),
        )
        return

    source, target = DIRECTION_MAP[direction]

    try:
        result = await translator.translate(message.text, source=source, target=target)
    except TranslationError:
        await message.answer("⚠️ Translation failed. Please try again later.")
        return

    await message.answer(result)

    # Send voice message with TTS
    audio_path = await tts.generate_audio(result, lang=target)
    if audio_path:
        try:
            voice_file = FSInputFile(audio_path)
            await message.answer_voice(voice=voice_file)
        except Exception as e:
            logger.error("Failed to send voice: %s", e)
        finally:
            if os.path.exists(audio_path):
                os.remove(audio_path)


@router.message()
async def handle_non_text(message: types.Message, state: FSMContext) -> None:
    current_state = await state.get_state()
    if current_state == TranslateState.ready_to_translate:
        await message.answer("❌ I can translate only text messages.")
    else:
        await state.set_state(TranslateState.choosing_direction)
        await message.answer(
            "👋 Welcome!\n\nI can translate text.\n\nChoose the translation direction:",
            reply_markup=direction_keyboard(),
        )
