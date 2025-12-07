import logging
import random
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

API_TOKEN = "8453744219:AAGNjHO7tKmFPgMlwqQTBzXTLmaBFz9ZHgw"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Вопросы
questions = [
    {
        "q": "Как зовут Моргенштерна по паспорту?",
        "options": ["Улицкий Алишер Тагирович", "Моргенштерн Алишер Тагирович", "Валеев Алишер Тагирович"],
        "correct": "Моргенштерн Алишер Тагирович",
        "media": {"type": "photo", "url": "https://cdnstatic.rg.ru/uploads/images/2025/05/07/befef468c1c833c1622796145_ad0.jpg"}
    },
    {
        "q": "Самый популярный клип Моргенштерна на YouTube?",
        "options": ["Кадилак", "El Problema", "Дуло"],
        "correct": "Кадилак",
        "media": {"type": "photo", "url": "https://avatars.mds.yandex.net/get-entity_search/9708398/952135165/S600xU_2x"}
    },
    {
        "q": "В каком году вышел альбом «Легендарная пыль»?",
        "options": ["2023", "2020", "2021"],
        "correct": "2020",
        "media": {"type": "photo", "url": "https://i.ytimg.com/vi/s5DLEL0i2co/maxresdefault.jpg"}
    },
    {
        "q": "Как называется трек, посвящённый бывшей девушке Моргенштерна?",
        "options": ["Пососи", "Селяви", "Рататата"],
        "correct": "Селяви",
        "media": {"type": "photo", "url": "https://cdn.nur.kz/images/1120x630/b41d7360f7474e09.jpeg?version=1"}
    },
    {
        "q": "В каком городе родился Моргенштерн?",
        "options": ["Полоцк", "Казань", "Уфа"],
        "correct": "Уфа",
        "media": {"type": "photo", "url": "https://i.pinimg.com/736x/41/07/84/4107848aa237dc2072e20262797dae6e.jpg"}
    },
    {
        "q": "С какого проекта на YouTube Моргенштерн получил первую известность?",
        "options": ["Versus Battle", "#ИзиРеп", "RapNews"],
        "correct": "#ИзиРеп",
        "media": {"type": "photo", "url": "https://avatars.mds.yandex.net/i?id=164c3a576415b8a87d4e13d0ff8fa55eea33b435-8186163-images-thumbs&n=13"}
    },
    {
        "q": "Как называется его первый клип, снятый в 2010 году?",
        "options": ["«Новый Мерседес»", "«Ice»", "«Выше облаков»"],
        "correct": "«Выше облаков»",
        "media": {"type": "photo", "url": "https://i.pinimg.com/736x/67/4f/76/674f76414dce0c77a5382d4b43b501ae.jpg"}
    },
    {
        "q": "С кем Моргенштерн записал совместный хит «El Problema»?",
        "options": ["Элджей", "Тимати", "Чипинкос"],
        "correct": "Тимати",
        "media": {"type": "photo", "url": "https://i.ytimg.com/vi/Rtjb7zU9nsQ/maxresdefault.jpg"}
    },
    {
        "q": "В каком году Моргенштерн выпустил альбом «Million Dollar: Happiness»?",
        "options": ["2019", "2020", "2021"],
        "correct": "2021",
        "media": {"type": "photo", "url": "https://avatars.mds.yandex.net/i?id=31c658213ba1968b586e3bff3f4c6ce2e4b91f8f-16489618-images-thumbs&n=13"}
    },
    {
        "q": "Какой жанр музыки стал основным для Моргенштерна?",
        "options": ["Рок", "Рэп/Хип-хоп", "Электроника"],
        "correct": "Рэп/Хип-хоп",
        "media": {"type": "photo", "url": "https://cdn.nur.kz/images/1120x630/75382da92be562a5.jpeg?version=1"}
    },
]

# Состояние пользователя
user_progress = {}

def get_rank(score_percent):
    if score_percent <= 30:
        return "Лох"
    elif score_percent <= 60:
        return "Лашара"
    elif score_percent <= 90:
        return "Нормас"
    else:
        return "Заебись"

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    user_progress[message.from_user.id] = {"asked": [], "correct": 0, "points": 0, "current": None}
    await message.answer("Привет! 🎤 Викторина про Моргенштерна.\nНапиши /quiz чтобы начать.")

@dp.message_handler(commands=['quiz'])
async def quiz(message: types.Message):
    uid = message.from_user.id
    progress = user_progress.get(uid)

    if len(progress["asked"]) == len(questions):
        score = int(progress["correct"] / len(questions) * 100)
        rank = get_rank(score)
        await message.answer(f"🏆 Тест окончен!\nТы знаешь Моргенштерна на {score}%!\nТвой ранг: {rank}\nОчки: {progress['points']}")
        return

    available = [q for q in questions if q["q"] not in progress["asked"]]
    q = random.choice(available)

    progress["asked"].append(q["q"])
    progress["current"] = q

    ikb = InlineKeyboardMarkup()
    for option in q["options"]:
        ikb.add(InlineKeyboardButton(option, callback_data=option))

    if q["media"]["type"] == "photo":
        await message.answer_photo(q["media"]["url"], caption=f"❓ {q['q']}", reply_markup=ikb)
    else:
        await message.answer(f"❓ {q['q']}", reply_markup=ikb)

@dp.callback_query_handler()
async def process_answer(callback_query: types.CallbackQuery):
    uid = callback_query.from_user.id
    progress = user_progress.get(uid)
    q = progress["current"]

    user_answer = callback_query.data

    if user_answer == q["correct"]:
        progress["correct"] += 1
        progress["points"] += 10
        prefix = "✅ Верно!\n"
    else:
        prefix = f"❌ Неверно! Правильный ответ: {q['correct']}\n"

    progress["current"] = None

    available = [qq for qq in questions if qq["q"] not in progress["asked"]]

    if not available:
        score = int(progress["correct"] / len(questions) * 100)
        rank = get_rank(score)
        await bot.send_message(uid, f"🏁 {prefix}Тест окончен!\nТы знаешь Моргенштерна на {score}%!\nТвой ранг: {rank}\nОчки: {progress['points']}")
        return

    next_q = random.choice(available)
    progress["asked"].append(next_q["q"])
    progress["current"] = next_q

    ikb = InlineKeyboardMarkup()
    for option in next_q["options"]:
        ikb.add(InlineKeyboardButton(option, callback_data=option))

    caption = f"{prefix}❓ Следующий вопрос:\n{next_q['q']}"

    if next_q["media"]["type"] == "photo":
        await bot.send_photo(uid, next_q["media"]["url"], caption=caption, reply_markup=ikb)
    else:
        await bot.send_message(uid, caption, reply_markup=ikb)

if __name__ == '__main__':
    print("Бот запущен...")
    executor.start_polling(dp, skip_updates=True)
