from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.menu import main_menu

router = Router()


@router.callback_query(F.data == "rules")
async def game_rules(callback: CallbackQuery):

    await callback.message.answer(
        "📖 ПРАВИЛА ГРИ «ПРАВДА ЧИ ДІЯ»\n\n"

        "1️⃣ Обери режим: Правда або Дія.\n\n"

        "2️⃣ Обери рівень складності:\n"
        "🟢 Легкий — прості запитання та завдання.\n"
        "🟡 Середній — цікавіші та особистіші.\n"
        "🔴 Складний — складніші запитання "
        "та творчі випробування.\n\n"

        "3️⃣ Отримай випадкове запитання або завдання.\n\n"

        "4️⃣ Натисни «Наступне», щоб продовжити гру.\n\n"

        "5️⃣ Натисни «Головне меню», щоб змінити режим.\n\n"

        "⚠️ Важливо:\n"
        "• Не можна змушувати інших грати.\n"
        "• Кожен може відмовитися від завдання.\n"
        "• Заборонені небезпечні та принизливі завдання.\n\n"

        "🎉 Головне правило — грати весело!",
        reply_markup=main_menu()
    )

    await callback.answer()


@router.callback_query(F.data == "help")
async def help_command(callback: CallbackQuery):

    await callback.message.answer(
        "ℹ️ ДОПОМОГА\n\n"
        "Цей бот створений для гри «Правда чи дія».\n\n"
        "🤫 Правда — отримуй запитання.\n"
        "🔥 Дія — отримуй завдання.\n"
        "🎚 Рівні — обирай складність гри.\n"
        "🔄 Наступне — отримуй нове запитання "
        "або завдання.\n\n"
        "Приємної гри! ❤️",
        reply_markup=main_menu()
    )

    await callback.answer()