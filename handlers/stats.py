from aiogram import Router, types
from aiogram.filters.command import Command

from database import get_all_scores

router = Router()


@router.message(Command("stats"))
async def show_stats(message: types.Message):
    data = await get_all_scores()

    if not data:
        await message.answer("Пока нет результатов.")
        return

    text = "🏆 Рейтинг игроков:\n\n"

    for i, (username, score) in enumerate(data[:10], start=1):
        name = username if username else "Аноним"
        text += f"{i}. {name} — {score} баллов\n"

    await message.answer(text)