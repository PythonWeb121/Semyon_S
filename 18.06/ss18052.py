import asyncio
import threading
import multiprocessing as mp
import logging
import os
import re
import datetime

# настройка логироварие 
logging.basicConfig(
    filename='app_log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)
# ЧЧ:ММ
TIME_PATTERN = re.compile(r'(\d{2}):(\d{2})')

def load_tasks_from_file(file_path='tasks.txt'):
    """Функция для первичной проверки и чтения строк из файла"""
    if not os.path.exists(file_path):
        logging.error(f'Файл {file_path} не существует')
        print(f'Файл {file_path} не существует')
        return None
    
    if os.path.getsize(file_path) == 0:
        logging.warning(f'Файл {file_path} пуст')
        print(f'предупреждение: Файл {file_path} пуст')
        return None
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = [l.strip() for l in f if l.strip()]
    return lines

def parse_tasks(lines):
    """парсит строки из файла, выделяя время и описание задачи"""
    parsed_tasks = []

    for l in lines:
        match = TIME_PATTERN.search(l) #ищем шаблон времени в строке
        if match:
            task_time = match.group(0) #извлекаем найденное время
            task_text = l
            parsed_tasks.append({
                'time': task_time,
                'text': task_text
            })
    return parsed_tasks


async def check_tasks_loop(active_tasks):
    """Асихронный цикл проверки наступления времени задач"""
    print('Проверка запущена')
    logging.info('Мониторинг запущен')
    while active_tasks:
        now = datetime.datetime.now().strftime("%H:%M")
        to_remove = []
        for task in active_tasks:
            if task['time'] == now:
                print('\a')
                print(f'напоминание: {task['text']}')
                logging.info(f'отправлено уведомление для задачи: {task['text']}')
                to_remove.append(task)
        for task in to_remove:
            active_tasks.remove(task)

        await asyncio.sleep(10)

if __name__ == '__main__':
    logging.info('программа запущена')
    tasks = load_tasks_from_file()
    # print(tasks)
    result_parse = parse_tasks(tasks)
    print(result_parse)

