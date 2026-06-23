# ассихронность
# async def - корутина, возвращает план действия
# await - ожидание. ждет внешнее событие. временно отдает управление для выполнения других задач

import time

def run_washing_machine():
    print('[стирка]вкл')
    time.sleep(3)
    print('[стирка]выкл')

def bake_chicken():
    print('[духовка]вкл')
    time.sleep(5)
    print('[духовка]выкл')

def main():
    start = time.time()
    run_washing_machine()
    bake_chicken()
    end = time.time()
    print(end-start)
main()

print(time.time())

import asyncio

async def run_washing_machine_a():
    print('[стирка]вкл')
    await asyncio.sleep(3)
    print('[стирка]выкл')
    return 'чистая одежда'

async def bake_chicken_a():
    print('[духовка]вкл')
    await asyncio.sleep(5)
    print('[духовка]выкл')
    return 'еда готова'

async def main_a():
    start = time.time()
    result = await asyncio.gather(run_washing_machine_a(),bake_chicken_a())
    end = time.time()
    print(result)
    print(end-start)

asyncio.run(main_a())

#.gather - ждет выполнения всех задач перед результатом