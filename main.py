import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import CommandStart

TOKEN = "8409017083:AAEGeT30MF0aswnVRaDhBkwlV4FFUadUMF0"
ADMIN_CHAT_ID = -1001234567890  # ID канала или группы админов

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Кнопка подачи заявки
def get_apply_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📩 Подать заявку", callback_data="apply")]
        ]
    )
    return keyboard

# Кнопки для админа
def get_admin_keyboard(user_id):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Принять", callback_data=f"accept_{user_id}"),
                InlineKeyboardButton(text="❌ Отклонить", callback_data=f"reject_{user_id}")
            ]
        ]
    )
    return keyboard

# Старт
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Нажми кнопку ниже, чтобы подать заявку в канал Brawl Stars 🎮",
        reply_markup=get_apply_keyboard()
    )

# Обработка заявки
@dp.callback_query(F.data == "apply")
async def apply(callback: types.CallbackQuery):
    user = callback.from_user

    # Отправка заявки админу/в канал
    await bot.send_message(
        ADMIN_CHAT_ID,
        f"📩 Новая заявка!\n\n"
        f"👤 Пользователь: @{user.username}\n"
        f"🆔 ID: {user.id}",
        reply_markup=get_admin_keyboard(user.id)
    )

    # Ответ пользователю с условиями
    await callback.message.answer(
        "📋 Условия вступления:\n\n"
        "🏆 Минимум 20000 трофеев\n"
        "⚡ Активность каждый день\n"
        "💬 Участие в чате\n\n"
        "⏳ Ожидай решения администратора"
    )

    await callback.answer()

# Принятие заявки
@dp.callback_query(F.data.startswith("accept_"))
async def accept(callback: types.CallbackQuery):
    user_id = int(callback.data.split("_")[1])

    await bot.send_message(
        user_id,
        "🎉 Твоя заявка принята!\n\n"
        "Добро пожаловать в канал! 🚀"
    )

    await callback.message.edit_text("✅ Заявка принята")
    await callback.answer()

# Отклонение заявки
@dp.callback_query(F.data.startswith("reject_"))
async def reject(callback: types.CallbackQuery):
    user_id = int(callback.data.split("_")[1])

    await bot.send_message(
        user_id,
        "❌ К сожалению, заявка отклонена.\n"
        "Попробуй позже, когда будешь соответствовать условиям."
    )

    await callback.message.edit_text("❌ Заявка отклонена")
    await callback.answer()

# Запуск
async def main():
    print("Бот запущен 🚀")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())