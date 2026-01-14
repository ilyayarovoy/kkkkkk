from aiogram.fsm.state import StatesGroup, State

class ReviewState(StatesGroup):
    review_from_user = State()