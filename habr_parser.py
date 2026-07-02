import requests
from bs4 import BeautifulSoup

## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = "https://habr.com/ru/all/"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def get_articles():
    response = requests.get(URL, headers=HEADERS)
    
    if response.status_code != 200:
        print(f"Ошибка при получении страницы: {response.status_code}")
        return
    
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article', class_='tm-articles-list__item')
    
    print(f"Найдено статей: {len(articles)}\n")
    
    matched_articles = []
    
    for article in articles:
        # === 1. Заголовок ===
        title_tag = article.find('a', class_='tm-title__link')
        if not title_tag:
            continue
        title = title_tag.text.strip()
        link = "https://habr.com" + title_tag['href']
        
        # === 2. Дата (исправлено) ===
        # Ищем time внутри контейнера с классом tm-article-datetime-published
        datetime_container = article.find('span', class_='tm-article-datetime-published')
        if datetime_container:
            time_tag = datetime_container.find('time')
            if time_tag and time_tag.has_attr('datetime'):
                date = time_tag['datetime']
            else:
                date = datetime_container.text.strip()
        else:
            # Альтернативный способ: ищем любой time в статье
            time_tag = article.find('time')
            if time_tag:
                date = time_tag['datetime'] if time_tag.has_attr('datetime') else time_tag.text.strip()
            else:
                date = "Дата не найдена"
        
        # === 3. Собираем ВСЮ видимую информацию из карточки ===
        text_parts = []
        
        # 3.1 Заголовок
        text_parts.append(title)
        
        # 3.2 Хабы (разделы)
        hubs = article.find_all('a', class_='tm-publication-hub__link')
        for hub in hubs:
            text_parts.append(hub.text.strip())
        
        # 3.3 Превью (текст статьи)
        lead = article.find('div', class_='lead')
        if lead:
            text_parts.append(lead.text.strip())
        
        # 3.4 Лейблы (тип статьи)
        labels = article.find_all('span', class_='publication-label')
        for label in labels:
            text_parts.append(label.text.strip())
        
        # 3.5 Теги
        tags = article.find_all('a', class_='tm-article-snippet__tag')
        for tag in tags:
            text_parts.append(tag.text.strip())
        
        # === 4. Объединяем весь текст для поиска ===
        full_text = " ".join(text_parts).lower()
        
        # === 5. Проверка ключевых слов ===
        if any(keyword.lower() in full_text for keyword in KEYWORDS):
            matched_articles.append({
                'date': date,
                'title': title,
                'link': link
            })
    
    # === 6. Вывод результата ===
    print("=" * 80)
    print(f"Статьи, содержащие ключевые слова {KEYWORDS}:")
    print("=" * 80)
    
    if matched_articles:
        for article in matched_articles:
            print(f"{article['date']} – {article['title']} – {article['link']}")
        print(f"\nВсего найдено: {len(matched_articles)} статей")
    else:
        print("Статей с заданными ключевыми словами не найдено.")

if __name__ == "__main__":
    get_articles()
