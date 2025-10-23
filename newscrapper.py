import requests
from bs4 import BeautifulSoup

url = "https://news.google.co.in/"

response = requests.get(url)
response.raise_for_status()  

soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2")

cleaned_headlines = []
for h in headlines:
    text = h.get_text(strip=True)
    if text and text not in cleaned_headlines:  
        cleaned_headlines.append(text)

with open("headlines.txt", "w", encoding="utf-8") as f:
    for idx, headline in enumerate(cleaned_headlines, 1):
        f.write(f"{idx}. {headline}\n")

print(f"✅ {len(cleaned_headlines)} headlines scraped and saved to headlines.txt!")
