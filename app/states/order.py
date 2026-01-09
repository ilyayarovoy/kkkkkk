from aiogram.fsm.state import StatesGroup, State

class OrderState(StatesGroup):
    waiting_for_product = State()
    waiting_for_quantity = State()


