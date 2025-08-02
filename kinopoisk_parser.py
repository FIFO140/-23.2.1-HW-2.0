import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
BASE_URL = "https://www.kinopoisk.ru/user/173403258/votes/"
DOMAIN = "https://www.kinopoisk.ru"

def parse_kinopoisk_votes():
    films = []
    page = 1

    while True:
        url = f"{BASE_URL}ord/date/page/{page}/#list"
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "lxml")
        items = soup.select("div.profileFilmsList div.item")
        if not items:
            break

        for item in items:
            name_tag = item.select_one(".nameRus a")
            name = name_tag.text.strip() if name_tag else "N/A"
            year = name_tag.text.strip().split("(")[-1].replace(")", "") if name_tag else "N/A"

            date = item.select_one("div.date").text.strip() if item.select_one("div.date") else "N/A"
            rating = item.select_one(".myVote")
            rating = rating.text.strip() if rating else "N/A"

            films.append({
                "Название": name,
                "Год": year,
                "Оценка": rating,
                "Дата": date
            })

        page += 1
        time.sleep(1)

    df = pd.DataFrame(films)
    df.to_excel("kinopoisk_ratings.xlsx", index=False)
    print("✅ Данные сохранены в kinopoisk_ratings.xlsx")

if __name__ == "__main__":
    parse_kinopoisk_votes()
