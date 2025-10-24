"""
Тестовый скрипт для проверки парсера mp3wr.com
"""
import asyncio
from mp3wr_parser import Mp3wrParser


async def test():
    print("=== Тест поиска на mp3wr.com ===")
    
    async with Mp3wrParser() as parser:
        # Тестируем поиск
        results = await parser.search("eminem", limit=5)
        
        print(f"\nНайдено треков: {len(results)}")
        
        if results:
            for i, track in enumerate(results, 1):
                print(f"\n{i}. {track['artist']} - {track['title']}")
                print(f"   URL: {track['download_url']}")
            
            # Пробуем скачать первый трек
            print("\n=== Тест скачивания ===")
            first_track = results[0]
            print(f"Скачиваю: {first_track['full_name']}")
            
            audio_data = await parser.download_track(first_track['download_url'])
            
            if audio_data:
                size_mb = len(audio_data) / 1024 / 1024
                print(f"✅ Успешно! Размер: {size_mb:.2f} МБ")
            else:
                print("❌ Не удалось скачать")
        else:
            print("\n❌ Треки не найдены")


if __name__ == '__main__':
    asyncio.run(test())
