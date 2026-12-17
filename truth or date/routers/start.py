from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from keyboards.menu import main_menu, difficulty_menu

router = Router()


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        "Привіт! 👋\n\n"
        "Ласкаво просимо до гри «Правда чи дія»! 🎲\n\n"
        "Тут ти зможеш перевірити свою чесність, "
        "сміливість та почуття гумору.\n\n"
        "Обирай свій режим гри:",
        reply_markup=main_menu()
    )


@router.callback_query(lambda c: c.data == "menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.answer(
        "🏠 Головне меню!\n\n"
        "Що обираєш?",
        reply_markup=main_menu()
    )

    await callback.answer()


@router.callback_query(lambda c: c.data in ["truth", "dare"])
async def choose_game(callback: CallbackQuery):

    if callback.data == "truth":
        text = "🤫 Ти обрав ПРАВДУ!\n\nОбери рівень складності:"
    else:
        text = "🔥 Ти обрав ДІЮ!\n\nОбери рівень складності:"

    await callback.message.answer(
        text,
        reply_markup=difficulty_menu(callback.data)
    )

    await callback.answer()