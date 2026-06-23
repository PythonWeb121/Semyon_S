import asyncio
import time
async def robot_cleaner():
    print('[пылесос]начал уборку')
    for i in range(1, 5):
        await asyncio.sleep(1)
        print(f'[пылесос] {i}')
    print('[пылесос]уборка завершена')
    return 'Готово'
async def main():
    start = time.time()
    vacuum_task = asyncio.create_task(robot_cleaner())
    print('[я]пошел смотреть сериал')
    await asyncio.sleep(2)
    print('[я]проверяю пылесос')
    if vacuum_task.done():
        print('[я]пылесос убрал')
    else:
        print('[я]пылесос не убрался')
        result = await vacuum_task
        print(f'[я]отчеь:{result}')
    end = time.time()
    print(end-start)

# asyncio.run(main())

import asyncio
import time
async def water_flower(name, duration):
    print(f'начинаю поливать{name}')
    await asyncio.sleep(duration)
    print(f'полив{name}полит')
    return f'{name}готов'

async def main():
    start_time = time.time()
    results = await asyncio.gather(water_flower("Фикс", 2), water_flower("Кактус", 1), water_flower("Орхидея", 3))
    stop_time = time.time() - start_time
    print(f"результат: {results}")
    print(stop_time)

asyncio.run(main())
