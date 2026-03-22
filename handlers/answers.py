from aiogram import Router, types, F

from database import get_quiz_index, update_quiz_index, increment_score, get_score
from quiz_data import quiz_data
from handlers.quiz import get_question

router = Router()


@router.callback_query(F.data.startswith("right|"))
async def right_answer(callback: types.CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)

    answer_text = callback.data.split("|")[1]

    await callback.message.answer(f"Ваш ответ: {answer_text}")
    await callback.message.answer("Верно!")

    await increment_score(callback.from_user.id)

    index = await get_quiz_index(callback.from_user.id) + 1
    await update_quiz_index(callback.from_user.id, index)

    if index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        score = await get_score(callback.from_user.id)
        total = len(quiz_data)

        await callback.message.answer(
            f"Квиз завершен!\nВаш результат: {score} из {total}"
        )


@router.callback_query(F.data.startswith("wrong|"))
async def wrong_answer(callback: types.CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)

    answer_text = callback.data.split("|")[1]

    index = await get_quiz_index(callback.from_user.id)
    correct = quiz_data[index]['correct_option']
    correct_text = quiz_data[index]['options'][correct]

    await callback.message.answer(f"Ваш ответ: {answer_text}")
    await callback.message.answer(f"Неправильно. Правильный ответ: {correct_text}")

    index += 1
    await update_quiz_index(callback.from_user.id, index)

    if index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        score = await get_score(callback.from_user.id)
        total = len(quiz_data)

        await callback.message.answer(
            f"Квиз завершен!\nВаш результат: {score} из {total}"
        )