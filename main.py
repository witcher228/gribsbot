import os
import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Настройка логов
logging.basicConfig(level=logging.INFO, stream=sys.stdout)

TOKEN = os.getenv('BOT_TOKEN')
MESSAGE = os.getenv('MESSAGE', 'Грибоеды под грибами МуХоМоРаМи!\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\n🍄\nГрибоеды под грибами МуХоМоРаМи!')#текст спама, для выноски текста на следующую строку(как при enter), используйте \n, потому что иначе скрипт сломается.


DELAY = int(os.getenv('DELAY', '1'))
DB_FILE = "active_chats.txt"

bot = Bot(token=TOKEN)
dp = Dispatcher()
tasks = {}

# --- Работа с базой данных ---
def save_chat(chat_id):
    """Добавляет ID чата в файл, если его там нет"""
    chats = get_active_chats()
    if str(chat_id) not in chats:
        with open(DB_FILE, "a") as f:
            f.write(f"{chat_id}\n")
        logging.info(f"Чат {chat_id} сохранен в базу.")

def get_active_chats():
    """Читает список ID чатов из файла"""
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return [line.strip() for line in f if line.strip()]

def remove_chat(chat_id):
    """Удаляет ID чата из файла"""
    chats = get_active_chats()
    if str(chat_id) in chats:
        chats.remove(str(chat_id))
        with open(DB_FILE, "w") as f:
            for c in chats:
                f.write(f"{c}\n")
        logging.info(f"Чат {chat_id} удален из базы.")

# --- Логика спама ---
async def start_spamming(chat_id):
    logging.info(f"Запущена рассылка в чате {chat_id}")
    while True:
        try:
            await bot.send_message(chat_id, MESSAGE)
            await asyncio.sleep(DELAY)
        except Exception as e:
            logging.error(f"Ошибка в чате {chat_id}: {e}")
            if "retry after" in str(e).lower():
                # Если поймали флуд-фильтр, ждем сколько просит Telegram
                wait = int(''.join(filter(str.isdigit, str(e))) or 60)
                await asyncio.sleep(wait)
            elif "chat not found" in str(e).lower() or "kicked" in str(e).lower():
                # Если бота выгнали, удаляем чат из базы и стопаем цикл
                remove_chat(chat_id)
                break
            else:
                # При прочих ошибках просто ждем минуту и пробуем снова
                await asyncio.sleep(60)

# --- Обработчики команд ---
@dp.message(Command("gribochki"))
async def cmd_test(message: types.Message):
    if message.chat.type == 'private':
        return await message.answer("Нах я тебе в личку спамить буду? В группу меня добавь и напиши команду /ebash")

    chat_id = message.chat.id
    if chat_id not in tasks:
        save_chat(chat_id)
        tasks[chat_id] = asyncio.create_task(start_spamming(chat_id))
        await message.answer(f"Спам начался")
    else:
        await message.answer("Рассылка уже активна.")

@dp.message(Command("otkinutsa"))
async def cmd_stop(message: types.Message):
    chat_id = message.chat.id
    if chat_id in tasks:
        tasks[chat_id].cancel()
        tasks.pop(chat_id)
    remove_chat(chat_id)
    await message.answer("Все больше не буду")

# --- Запуск ---
async def main():
    if not TOKEN:
        logging.error("Токен не найден")
        return

    # АВТОМАТИЧЕСКИЙ ПОДХВАТ ЗАДАЧ ПРИ СТАРТЕ
    active_ids = get_active_chats()
    logging.info(f"Найдено чатов в базе: {len(active_ids)}")
    
    for chat_id in active_ids:
        try:
            cid = int(chat_id)
            tasks[cid] = asyncio.create_task(start_spamming(cid))
            logging.info(f"Восстановлена работа в чате {cid}")
        except Exception as e:
            logging.error(f"Не удалось восстановить чат {chat_id}: {e}")

    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Бот остановлен вручную.")
