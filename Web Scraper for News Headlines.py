import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime


def fetch_headlines():
    url = "https://www.bbc.com/news"

    try:
        response = requests.get(url)
        response.raise_for_status()  # error handling

        soup = BeautifulSoup(response.text, "html.parser")

        headlines = []

        # Find headlines (BBC specific tags)
        for item in soup.find_all("h2"):
            text = item.get_text(strip=True)
            if text:
                headlines.append(text)

        return headlines

    except Exception as e:
        print("Error fetching data:", e)
        return []


def save_to_csv(headlines):
    file_name = "headlines.csv"

    with open(file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Headline", "Scraped Time"])

        for headline in headlines:
            writer.writerow([headline, datetime.now()])

    print(f"✅ Data saved to {file_name}")


def main():
    print("🔍 Scraping headlines...")

    headlines = fetch_headlines()

    if headlines:
        print(f"✅ Found {len(headlines)} headlines\n")

        for i, headline in enumerate(headlines[:10], start=1):
            print(f"{i}. {headline}")

        save_to_csv(headlines)
    else:
        print("❌ No headlines found.")


if __name__ == "__main__":
    main()