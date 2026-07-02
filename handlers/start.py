from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from keyboards.inline import direction_keyboard
from states.translate import TranslateState

router = Router()


@router.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext) -> None:
    await state.set_state(TranslateState.choosing_direction)
    await message.answer(
        "👋 Welcome!\n\nI can translate text.\n\nChoose the translation direction:",
        reply_markup=direction_keyboard(),
    )
