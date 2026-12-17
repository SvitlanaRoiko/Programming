from aiogram import Router
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command, CommandStart

router = Router()

# Повертає клавіатуру з вибором категорії (дані без класів — рядки через двокрапку)
def category_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌍 Країни", callback_data="cat:countries")],
        [InlineKeyboardButton(text="🏛 Столиці", callback_data="cat:capitals")],
        [InlineKeyboardButton(text="🐾 Тварини", callback_data="cat:animals")],
        [InlineKeyboardButton(text="💻 IT-терміни", callback_data="cat:it_terms")],
    ])


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привіт! Я бот «Ланцюжок слів» 🎮"

        "Я називаю слово — ти називаєш своє на останню букву мого слова, "
        "і так по колу. Хто не знайде слова — той програв!"

        "Обери тему гри:",
        reply_markup=category_keyboard(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Правила:"
        
        "1️⃣ Я починаю і називаю слово"
        "2️⃣ Твоє слово має починатися на останню букву мого слова"
        "3️⃣ Одне слово можна використати лише раз"
        "4️⃣ /end — закінчити гру"
        "5️⃣ /start — почати нову гру"
    )
