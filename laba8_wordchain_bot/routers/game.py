import random

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.filters import Command

from words import CATEGORIES
from storage import games

router = Router()

CATEGORY_NAMES = {
    "countries": "🌍 Країни",
    "capitals": "🏛 Столиці",
    "animals": "🐾 Тварини",
    "it_terms": "💻 IT-терміни",
}


SKIP = "ьй"

# Віддає останню значущу букву слова (пропускає «ь» та «й»)
def last_letter(word: str) -> str:
    word = word.strip().lower()
    for ch in reversed(word):
        if ch not in SKIP:
            return ch
    return ""


# Шукає випадкове слово з категорії на потрібну букву, яке ще не було
def find_word(category: str, letter: str, used: set) -> str | None:
    options = [w for w in CATEGORIES[category]
                 if w[0].lower() == letter and w.lower() not in used]
    return random.choice(options) if options else None


# Обробка натискання на кнопку категорії
@router.callback_query(F.data.startswith("cat:"))
async def start_game(callback: CallbackQuery):
    category = callback.data.split(":")[1]          # "cat:animals" -> "animals"
    used = set()
    bot_word = random.choice(CATEGORIES[category])  # бот починає гру
    used.add(bot_word.lower())

    games[callback.from_user.id] = {
        "category": category,
        "used": used,
        "last_letter": last_letter(bot_word),
    }

    await callback.message.answer(
        f"Тема: {CATEGORY_NAMES[category]}\n\n"
        f"Моє слово: <b>{bot_word}</b>\n"
        f"Твоя черга — слово на букву «{last_letter(bot_word).upper()}»",
        parse_mode="HTML"
    )
    await callback.answer()


# Приймаємо слова гравця
@router.message(F.text, ~F.text.startswith("/"))
async def player_turn(message: Message):
    user_id = message.from_user.id
    if user_id not in games:
        await message.answer("Гру ще не розпочато. Напиши /start 😉")
        return

    game = games[user_id]
    word = message.text.strip()

    # 1. Слово має починатися на потрібну букву
    if word[0].lower() != game["last_letter"]:
        await message.answer(
            f"❌ Слово має починатися на «{game['last_letter'].upper()}»!"
        )
        return

    # 2. Слово не повинно повторюватися
    if word.lower() in game["used"]:
        await message.answer("❌ Це слово вже було! Спробуй інше.")
        return

    game["used"].add(word.lower())
    letter = last_letter(word)  # на цю букву бот шукає своє слово

    # 3. Хід бота
    bot_word = find_word(game["category"], letter, game["used"])
    if bot_word is None:
        await message.answer(
            f"🎉 Я не знайшов слова на «{letter.upper()}»! Ти переміг! 🏆"
            "Напиши /start, щоб зіграти ще."
        )
        del games[user_id]
        return

    game["used"].add(bot_word.lower())
    game["last_letter"] = last_letter(bot_word)

    await message.answer(
        f"Добре! Моє слово: <b>{bot_word}</b>\n"
        f"Твоя черга — слово на букву «{game['last_letter'].upper()}»",
        parse_mode = "HTML"
    )


# Команда завершення гри
@router.message(Command("end"))
async def cmd_end(message: Message):
    if message.from_user.id in games:
        del games[message.from_user.id]
        await message.answer("Гру завершено. Заходь ще! 👋")
    else:
        await message.answer("Ти зараз не в грі 🤷")
