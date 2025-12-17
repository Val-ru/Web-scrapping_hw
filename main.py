# pip install requests
# pip install beautifulsoup4
# pip install lxml
from pprint import pprint
import requests
import bs4

KEYWORDS = ['дизайн','фото','web','python']

response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, features='lxml')

articles_div = soup.select_one('div.tm-articles-list')
articles_list = articles_div.select('div.tm-articles-list__item')

for article in articles_list:
    if KEYWORDS not in article:
        continue

    else:

        link = 'https://habr.com' + article.select_one('a.tm-article-datetime-published_link')['href']
        article_page = requests.get(link)

        soup_page = bs4.BeautifulSoup(article_page.text, features='lxml')
        title = soup_page.select_one('h2').text.strip()
        time = soup_page.select_one('time')['title']

        pprint('<' + time + '> - <' + title + '> - <' + link + '>')