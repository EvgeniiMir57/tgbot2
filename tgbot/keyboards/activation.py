from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data.operators import OPERATORS

def type_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="eSIM", callback_data="type_eSIM")],
        [InlineKeyboardButton(text="SIM", callback_data="type_SIM")],
        [InlineKeyboardButton(text="Вернуться назад", callback_data="back_main")]
    ])

def operator_keyboard(sim_type):
    kb = [
        [
            InlineKeyboardButton(
                text=f"{op['name']} — {op['price']}$ ({op['count']} шт.)",
                callback_data=f"operator_{op['name']}"
            )
        ] for op in OPERATORS[sim_type]
    ]
    kb.append([InlineKeyboardButton(text="Назад", callback_data="back_type")])
    return InlineKeyboardMarkup(inline_keyboard=kb)