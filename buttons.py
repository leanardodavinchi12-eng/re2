from aiogram.types import ReplyKeyboardMarkup,KeyboardButton


send_contact = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text=';Contact',request_contact=True)
        ]
    ]
)