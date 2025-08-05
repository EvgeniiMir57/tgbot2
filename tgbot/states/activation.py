from aiogram.fsm.state import StatesGroup, State

class ActivationStates(StatesGroup):
    choosing_type = State()
    choosing_operator = State()
    waiting_code = State()
    waiting_phone = State()