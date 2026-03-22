from aiogram import Router, types, F
from aiogram.filters.command import Command

from database import update_quiz_index, update_score, get_quiz_index
from quiz_data import quiz_data
from keyboards import generate_options_keyboard

router = Router()


async def get_question(message, user_id):
    index = await get_quiz_index(user_id)
    question = quiz_data[index]

    kb = generate_options_keyboard(
        question['options'],
        question['options'][question['correct_option']]
    )

    await message.answer(question['question'], reply_markup=kb)


async def new_quiz(message):
    user = message.from_user

    await update_quiz_index(
        user.id,
        0,
        username=user.username or user.first_name
    )

    await update_score(user.id, 0)
    await get_question(message, user.id)


@router.message(F.text == "Начать игру")
@router.message(Command("quiz"))
async def cmd_quiz(message: types.Message):
    await message.answer("Давайте начнем квиз!")
    await new_quiz(message)