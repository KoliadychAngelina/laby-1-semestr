import os
from dotenv import load_dotenv
from bot import create_bot


def main():
    load_dotenv()

    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Токен не знайдено!")

    bot = create_bot(token)

    print("Бот запущений!")

    bot.run_polling()


if __name__ == "__main__":
    main()