from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from states.activation import ActivationStates
from keyboards.activation import type_keyboard, operator_keyboard
from data.operators import OPERATORS

router = Router()

@router.message(F.text == "Активировать")
async def activate_start(message: types.Message, state: FSMContext):
    await message.answer("Выберите тип активации:", reply_markup=type_keyboard())
    await state.set_state(ActivationStates.choosing_type)

@router.callback_query(F.data.startswith("type_"))
async def choose_type(callback: types.CallbackQuery, state: FSMContext):
    sim_type = callback.data.split("_")[1]
    await state.update_data(sim_type=sim_type)
    await callback.message.edit_text("Выберите оператора:", reply_markup=operator_keyboard(sim_type))
    await state.set_state(ActivationStates.choosing_operator)

@router.callback_query(F.data.startswith("operator_"))
async def choose_operator(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    sim_type = data.get("sim_type")
    operator_name = callback.data.split("_")[1]
    operator = next((op for op in OPERATORS[sim_type] if op["name"] == operator_name), None)
    if not operator or operator["count"] <= 0:
        await callback.answer("Нет доступных активаций для этого оператора.", show_alert=True)
        return
    # TODO: Реализовать реальную проверку баланса пользователя
    user_balance = 10  # пример
    if user_balance < operator["price"]:
        await callback.message.edit_text(
            f"Недостаточно средств. Пополните баланс на {operator['price'] - user_balance}$"
        )
        return
    # TODO: Списать средства, уменьшить количество активаций
    operator["count"] -= 1
    await state.update_data(operator=operator_name, price=operator["price"])
    await callback.message.edit_text("Отправьте уникальный код для активации:")
    await state.set_state(ActivationStates.waiting_code)

@router.message(ActivationStates.waiting_code)
async def get_code(message: types.Message, state: FSMContext):
    await state.update_data(code=message.text)
    await message.answer("Теперь отправьте номер телефона в формате +71234567890:")
    await state.set_state(ActivationStates.waiting_phone)

@router.message(ActivationStates.waiting_phone)
async def get_phone(message: types.Message, state: FSMContext):
    phone = message.text
    if not phone.startswith("+7") or not phone[1:].isdigit() or len(phone) != 12:
        await message.answer("Неверный формат номера. Попробуйте снова.")
        return
    data = await state.get_data()
    # TODO: Отправить данные админу (замените на свой admin_id)
    admin_id = 123456789
    await message.bot.send_message(
        admin_id,
        f"Активация: {data['sim_type']} {data['operator']} {data['price']}$\n"
        f"Код: {data['code']}\nТелефон: {phone}\nПользователь: {message.from_user.id}"
    )
    await message.answer("Данные отправлены на обработку. Ожидайте подтверждения.")
    await state.clear()