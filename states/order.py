from aiogram.fsm.state import StatesGroup, State

class OrderState(StatesGroup):
    product = State()
    quantity = State()