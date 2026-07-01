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
    
    # === ОТЛАДКА: посмотрим, что мы извлекаем ===
    for i, article in enumerate(articles[:3]):  # Первые 3 статьи для проверки
        print(f"\n--- Статья {i+1} ---")
        
        title_tag = article.find('a', class_='tm-title__link')
        title = title_tag.text.strip() if title_tag else "Заголовок не найден"
        print(f"Заголовок: {title}")
        
        preview_tag = article.find('div', class_='tm-article-body')
        preview_text = preview_tag.text.strip() if preview_tag else "Превью не найдено"
        print(f"Превью (первые 100 символов): {preview_text[:100]}...")
        
        full_text = (title + " " + preview_text).lower()
        print(f"Текст для поиска: {full_text[:150]}...")
        
        found_keywords = [kw for kw in KEYWORDS if kw.lower() in full_text]
        print(f"Найденные ключевые слова: {found_keywords}")
    # ===========================================
    
    matched_articles = []
    
    for article in articles:
        title_tag = article.find('a', class_='tm-title__link')
        if not title_tag:
            continue
        title = title_tag.text.strip()
        link = "https://habr.com" + title_tag['href']
        
        time_tag = article.find('time')
        if time_tag:
            date = time_tag['datetime'] if time_tag.has_attr('datetime') else time_tag.text.strip()
        else:
            date = "Дата не найдена"
        
        preview_tag = article.find('div', class_='tm-article-body')
        preview_text = preview_tag.text.strip() if preview_tag else ""
        
        full_text = (title + " " + preview_text).lower()
        
        if any(keyword.lower() in full_text for keyword in KEYWORDS):
            matched_articles.append({
                'date': date,
                'title': title,
                'link': link
            })
    
    print("\n" + "=" * 80)
    print(f"Статьи, содержащие ключевые слова {KEYWORDS}:")
    print("=" * 80)
    
    if matched_articles:
        for article in matched_articles:
            print(f"{article['date']} – {article['title']} – {article['link']}")
    else:
        print("Статей с заданными ключевыми словами не найдено.")

if __name__ == "__main__":
    get_articles()
