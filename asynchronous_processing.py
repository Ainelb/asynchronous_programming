import time
import requests
import asyncio
import aiohttp

urls = ["https://nelnel.com"] * 100

def load_url(url):
    response = requests.get(url)
    return response.status_code

start = time.time()

for url in urls:
    load_url(url)

end = time.time()
print('Обычная загрузка:', end - start)

async def async_load_url(session, url):
    async with session.get(url) as response:
        return response.status

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = []

        for url in urls:
            tasks.append(async_load_url(session, url))

        await asyncio.gather(*tasks)

start = time.time()

asyncio.run(main())

end = time.time()
print('Асинхронная загрузка:', end - start)

