"""
Тестовый скрипт для проверки парсера
"""
import asyncio
from sefon_parser import SefonParser


async def test_search():
    print("=== Тест поиска ===")
    async with SefonParser() as parser:
        results = await parser.search("eminem", limit=3)
        print(f"Найдено треков: {len(results)}")
        for i, track in enumerate(results, 1):
            print(f"\n{i}. {track['artist']} - {track['title']}")
            print(f"   URL: {track['track_url']}")
        
        if results:
            print("\n=== Тест скачивания первого трека ===")
            first_track = results[0]
            print(f"Скачиваю: {first_track['artist']} - {first_track['title']}")
            print(f"URL: {first_track['track_url']}")
            
            # Пробуем скачать
            audio_data = await parser.download_track(first_track['track_url'])
            
            if audio_data:
                print(f"✅ Успешно! Размер: {len(audio_data)} байт ({len(audio_data)/1024/1024:.2f} МБ)")
            else:
                print("❌ Не удалось скачать трек")
                
                # Давайте посмотрим на HTML страницы трека
                import aiohttp
                from bs4 import BeautifulSoup
                
                async with parser.session.get(first_track['track_url']) as response:
                    html = await response.text()
                    soup = BeautifulSoup(html, 'lxml')
                    
                    print("\n=== Анализ HTML ===")
                    
                    # Ищем audio тег
                    audio = soup.find('audio')
                    if audio:
                        print(f"Audio тег найден: {audio}")
                    else:
                        print("Audio тег не найден")
                    
                    # Ищем data-url
                    elements_with_data = soup.find_all(attrs={'data-url': True})
                    if elements_with_data:
                        print(f"\nНайдено элементов с data-url: {len(elements_with_data)}")
                        for elem in elements_with_data[:3]:
                            print(f"  - {elem.name}: {elem.get('data-url')}")
                    else:
                        print("\nЭлементы с data-url не найдены")
                    
                    # Ищем все ссылки со словом "скачать"
                    download_links = soup.find_all('a', string=lambda text: text and 'качать' in text.lower())
                    if download_links:
                        print(f"\nНайдено ссылок 'скачать': {len(download_links)}")
                        for link in download_links[:3]:
                            print(f"  - href: {link.get('href')}")
                            print(f"    class: {link.get('class')}")
                            print(f"    data: {link.attrs}")
                    else:
                        print("\nСсылки 'скачать' не найдены")
                    
                    # Поищем JavaScript код с MP3 ссылками
                    scripts = soup.find_all('script')
                    print(f"\nНайдено script тегов: {len(scripts)}")
                    
                    # Ищем ID трека
                    track_id = first_track['track_url'].split('/mp3/')[-1].split('-')[0]
                    print(f"\nID трека: {track_id}")
                    
                    # Пробуем разные API endpoints
                    api_urls = [
                        f"https://sefon.pro/api/mp3/{track_id}/",
                        f"https://sefon.pro/mp3/download/{track_id}/",
                        f"https://api.sefon.me/api/mp3/{track_id}/",
                    ]
                    
                    print("\n=== Проверка API endpoints ===")
                    for api_url in api_urls:
                        try:
                            async with parser.session.get(api_url) as resp:
                                print(f"\n{api_url}")
                                print(f"Статус: {resp.status}")
                                if resp.status == 200:
                                    content_type = resp.headers.get('content-type', '')
                                    print(f"Content-Type: {content_type}")
                                    if 'json' in content_type:
                                        data = await resp.json()
                                        print(f"JSON: {data}")
                                    elif 'audio' in content_type or 'octet' in content_type:
                                        print(f"✅ Это аудио файл! Размер: {resp.headers.get('content-length')}")
                        except Exception as e:
                            print(f"Ошибка: {e}")


if __name__ == '__main__':
    asyncio.run(test_search())
