from aiogram import Router, F
from aiogram.types import Message
from bot.db import search_books, get_book

router = Router()

@router.message(F.text == "/start")
async def start(message: Message):
    await message.answer("Привет 👋 Напиши название книги 📚")

@router.message(F.text)
async def find_book(message: Message):
    books = await search_books(message.text)

    if not books:
        await message.answer("Книги не найдены")
        return

    text = "Найдено:\n"
    for book in books:
        text += f"{book['id']}. {book['image']}\n {book['title']} - {book['author']}\n {books['description']}"

    text += "\nОтправь ID книги"
    await message.answer(text)

@router.message(F.text.regexp(r"^\d+$"))
async def send_book(message: Message):
    book = await get_book(int(message.text))
    if not book:
        await message.answer("Книга не найдена")
        return

    await message.answer_document(
        document=open(book["file_path"], "rb"),
        caption=book["title"]
    )