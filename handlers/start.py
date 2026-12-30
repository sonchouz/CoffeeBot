#Начало работы бота
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
import aiohttp

from keyboards.main_menu import get_main_menu


router = Router()

PROMOTIONS_URL = "http://127.0.0.1:8080/promotions"

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "☕ Добро пожаловать в кофейню!\n\n"
        "Здесь вы сможете:\n"
        "🎁 Проверять бонусный баланс\n"
        "🆕 Узнавать о новинках\n"
        "🔥 Просматривать акции\n"
        "🔔 Управлять уведомлениями\n"
        "👤 Просматривать свой профиль",
        reply_markup=get_main_menu(),
    )


@router.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(
        "Используйте кнопки главного меню "
        "для выбора нужного раздела.",
        reply_markup=get_main_menu(),
    )


@router.message(F.text == "🎁 Бонусы")
async def bonuses_handler(message: Message):
    await message.answer(
        "🎁 Просмотр бонусного баланса "
        "появится в следующем модуле."
    )


@router.message(F.text == "🆕 Новинки")
async def news_handler(message: Message):
    await message.answer(
        "🆕 Здесь будут отображаться новинки кофейни."
    )


@router.message(F.text == "🔥 Акции")
async def promotions_handler(message: Message):
    await message.answer("⏳ Загружаю актуальные акции...")

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(PROMOTIONS_URL, timeout=5) as response:
                if response.status != 200:
                    await message.answer("❌ Сервер акций не отвечает.")
                    return
                promotions = await response.json()
    except Exception as e:
        print(f"Ошибка запроса к локальному серверу: {e}")
        await message.answer("⚠️ Не удалось получить данные об акциях.")
        return

    if not promotions:
        await message.answer("😔 Сейчас нет активных акций. Следите за обновлениями!")
        return

    for promo in promotions:
        text = (
            f"🔥 <b>{promo.get('name', 'Без названия')}</b>\n"
            f"📅 <i>{promo.get('date_start', '')} — {promo.get('date_end', '')}</i>\n\n"
            f"📝 {promo.get('description', '')}"
        )
        await message.answer(text, parse_mode="HTML")



@router.message(F.text == "🔔 Уведомления")
async def notifications_handler(message: Message):
    await message.answer(
        "🔔 Здесь можно будет управлять подписками."
    )


@router.message(F.text == "👤 Мой профиль")
async def profile_handler(message: Message):
    await message.answer(
        "👤 Здесь будет информация о вашем профиле."
    )
