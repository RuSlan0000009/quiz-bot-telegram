from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import types


def generate_options_keyboard(options, correct_option):
    builder = InlineKeyboardBuilder()

    for option in options:
        builder.add(types.InlineKeyboardButton(
            text=option,
            callback_data=f"{'right' if option == correct_option else 'wrong'}|{option}"
        ))

    builder.adjust(1)
    return builder.as_markup()