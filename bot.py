# bot.py
import asyncio
import logging
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

# Включаем логи (удобно отлаживать)
logging.basicConfig(level=logging.INFO)

# Сюда вставь свой токен
TOKEN = "8489084720:AAFfWQynQPcglvbOJdORba3OFQY-NpO9lGc"

bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


class GuessGame(StatesGroup):
    guessing = State()


@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await message.answer(
        "Привет! Я бот-игра 'Угадай число' 🎲\n"
        "Я загадал число от 1 до 100\n\n"
        "Напиши /play чтобы начать!"
    )


@dp.message(Command("play"))
async def play(message: types.Message, state: FSMContext):
    number = random.randint(1, 100)
    await state.update_data(secret_number=number, attempts=0)
    await state.set_state(GuessGame.guessing)

    await message.answer(
        "Я загадал число от 1 до 100!\n"
        "Сколько попыток тебе понадобится? 😉\n\n"
        "Пиши число:"
    )


@dp.message(GuessGame.guessing)
async def process_guess(message: types.Message, state: FSMContext):
    data = await state.get_data()
    secret = data["secret_number"]
    attempts = data.get("attempts", 0) + 1
    await state.update_data(attempts=attempts)

    try:
        guess = int(message.text)
    except ValueError:
        await message.answer("Пиши именно число!")
        return

    if guess == secret:
        await message.answer(
            f"Красавчик! Угадал за {attempts} попыток! 🔥\n"
            "Ещё раз? → /play"
        )
        await state.clear()
    elif guess < secret:
        await message.answer("Бери выше ↑")
    else:
        await message.answer("Бери ниже ↓")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())