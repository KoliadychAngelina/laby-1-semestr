import random

from aiogram import Router, F
from aiogram.types import CallbackQuery

from data.questions import TRUTH_QUESTIONS, DARE_TASKS
from keyboards.menu import game_buttons

router = Router()


LEVEL_NAMES = {
    "easy": "🟢 Легкий",
    "medium": "🟡 Середній",
    "hard": "🔴 Складний"
}


@router.callback_query(
    F.data.startswith("truth_") | F.data.startswith("dare_")
)
async def play_game(callback: CallbackQuery):

    # Розділяємо дані кнопки
    game_type, level = callback.data.split("_")

    # Перевіряємо рівень складності
    if level not in LEVEL_NAMES:
        await callback.answer("Невідомий рівень!", show_alert=True)
        return

    # Вибираємо потрібний список
    if game_type == "truth":
        item = random.choice(TRUTH_QUESTIONS[level])
        title = "🤫 ТВОЯ ПРАВДА"
    else:
        item = random.choice(DARE_TASKS[level])
        title = "🔥 ТВОЯ ДІЯ"

    await callback.message.answer(
        f"{title}\n\n"
        f"Складність: {LEVEL_NAMES[level]}\n\n"
        f"🎲 {item}",
        reply_markup=game_buttons(game_type, level)
    )

    await callback.answer()