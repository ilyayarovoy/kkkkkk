from aiogram.fsm.state import StatesGroup, State

class SupportState(StatesGroup):
    response_from_user = State()
