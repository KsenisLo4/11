import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "8503617137:AAFbhlp78WsyVkkMQqwUb4Wm3HLSOu_PCtQ"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет, я твой бот в тг")

@dp.message(Command("hi"))
async def cmd_hi(message: types.Message):
    await message.answer("Я не хочу учить стереометрию")

@dp.message(Command("about"))
async def cmd_about(message: types.Message):
    await message.answer("Этот бот будет создаваться как минимум месяц, а может и больше, а может это вообще маленький эксперимент")


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    
    help_text = """
    Доступные команды:
    /start - Начать работу
    /hi - Интересный факт 
    /help - Справка
    /about - О боте
    /random - Вывод случайного числа
    """
    await message.answer(help_text)

@dp.message(Command("random"))
async def cmd_random(message: types.Message):
    await message.answer(str(random.randint(1, 10)))
    
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

