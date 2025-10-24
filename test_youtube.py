"""
Тестовый скрипт для проверки YouTube downloader
"""
import asyncio
from youtube_downloader import YouTubeDownloader


async def test():
    print("=== Тест YouTube Downloader ===\n")
    
    downloader = YouTubeDownloader()
    
    # Тестируем поиск
    print("Поиск: eminem lose yourself")
    tracks = await downloader.search("eminem lose yourself", limit=3)
    
    print(f"\nНайдено треков: {len(tracks)}")
    
    if tracks:
        for i, track in enumerate(tracks, 1):
            print(f"\n{i}. {track['title']}")
            print(f"   Исполнитель: {track['artist']}")
            print(f"   Длительность: {track['duration']}")
            print(f"   URL: {track['url']}")
        
        # Пробуем скачать первый трек
        print("\n" + "="*50)
        print("=== Тест скачивания ===")
        first_track = tracks[0]
        print(f"\nСкачиваю: {first_track['title']}")
        print(f"URL: {first_track['url']}")
        
        audio_data = await downloader.download_track(first_track['url'])
        
        if audio_data:
            size_mb = len(audio_data) / 1024 / 1024
            print(f"\n✅ Успешно скачано!")
            print(f"Размер: {size_mb:.2f} МБ")
        else:
            print("\n❌ Не удалось скачать трек")
    else:
        print("\n❌ Треки не найдены")


if __name__ == '__main__':
    asyncio.run(test())
