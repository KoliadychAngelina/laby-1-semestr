from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🤫 Правда",
                    callback_data="truth"
                ),
                InlineKeyboardButton(
                    text="🔥 Дія",
                    callback_data="dare"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📖 Правила гри",
                    callback_data="rules"
                )
            ],
            [
                InlineKeyboardButton(
                    text="ℹ️ Допомога",
                    callback_data="help"
                )
            ]
        ]
    )
    return keyboard


def difficulty_menu(game_type):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🟢 Легкий",
                    callback_data=f"{game_type}_easy"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🟡 Середній",
                    callback_data=f"{game_type}_medium"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔴 Складний",
                    callback_data=f"{game_type}_hard"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data="menu"
                )
            ]
        ]
    )
    return keyboard


def game_buttons(game_type, level):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔄 Наступне",
                    callback_data=f"{game_type}_{level}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🏠 Головне меню",
                    callback_data="menu"
                )
            ]
        ]
    )
    return keyboard