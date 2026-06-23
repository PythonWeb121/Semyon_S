# import time 

# def worker_pipe(conn):
#     print('[worker] процесс запущен')
#     time.sleep(1)
#     conn.send('привет из дочернего процесса') #отправка
#     parent_msg = conn.recv() #получение 
#     print('[worker]', parent_msg)
#     conn.close() #закрыть канал связи

# if __name__ == '__main__':
#     # создаем  две стороны одного канала
#     parent_conn, child_conn = Pipe()
#     p = Process(target=worker_pipe, args=(child_conn))
#     p.start()
#     print('[main] ожидание данных')
#     received_msg = parent_conn.recv()
#     print('[main] получено', received_msg)
#     parent_conn.send('и тебе привет')
#     p.join()
#     print('[main] дочерний процесс завершен')

# пул процессов
# 1) пул создает процессы = кол ядер
# 2) передаем ему задачу и список данных
# 3) сам распределяет элементы по свободным процессам
# 4) собирает результаты
# 5) возвращает в правильном порядке

from multiprocessing import Process
from concurrent.futures import ProcessPoolExecutor
import os

def square_worker(x):
    print(f'число {x} обрабатывается в процессе [PID] {os.getpid()}')
    return x * x
if __name__ == '__main__':
    numbers = [x for x in range(1000)]
    # max_workers максимальное колво процессов
    print(os.cpu_count())
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = executor.map(square_worker, numbers)

    print('\nФинальный результат')
    print(list(results))

# CPU-bound (зависимые от процесса)
# I/O (зависимые от ввода/вывода)
# GIL - global interpreter lock

# daemon process
from multiprocessing import process
import time
import sys

def heavy_worker():
    print('[worker] Старт цикла')
    try:
        while True:
            print('[worker] я работаю')
            time.sleep(0.5)
    except BaseException as e:
        print(f'[worker] получен сигнал прерывания', e)

if __name__ == '__main__':
    p = Process(target=heavy_worker)
    p.start()
    time.sleep(3)
    print('[main] процесс работает слишком долго')
    p.terminate() #посылает сигнал SIGTERM
    p.join()
    print(f'[main] процесс остановки, код выхода {p.exitcode}')