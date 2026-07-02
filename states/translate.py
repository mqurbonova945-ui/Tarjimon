from aiogram.fsm.state import State, StatesGroup


class TranslateState(StatesGroup):
    choosing_direction = State()
    ready_to_translate = State()
