import os
import requests
from datetime import datetime
from bs4 import BeautifulSoup

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = "1463828685"

SEARCH_TERMS = [
    "python developer fresher bangalore careers",
    "django developer fresher bangalore careers",
    "backend developer fresher bangalore careers",
    "software engineer graduate bangalore careers",
    "associate software engineer fresher bangalore careers",
    "graduate engineer trainee software bangalore careers",
    "python developer remote fresher careers",
    "backend engineer remote fresher careers"
]

KEYWORDS = [
    "python", "django", "backend",
    "software engineer", "associate engineer",
    "graduate engineer trainee", "api",
    "linux", "developer", "sde"
]

EXCLUDE = [
    "2 years", "3 years", "senior",
    "frontend", "react", "angular",
    "support", "testing", "java developer"
]


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, json=payload)


def search_jobs():
    jobs_found = []

    for term in SEARCH_TERMS:
        try:
            url = f"https://www.google.com/search?q={term.replace(' ', '+')}"

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")

            for link in soup.find_all("a"):
                href = link.get("href")

                if href and "http" in href:
                    text = link.get_text().lower()

                    if any(k in text for k in KEYWORDS):
                        if not any(x in text for x in EXCLUDE):

                            jobs_found.append(
                                f"🚀 Job Match Found\n\n"
                                f"Search: {term}\n"
                                f"Link: {href}"
                            )

        except Exception:
            continue

    return jobs_found


if __name__ == "__main__":
    jobs = search_jobs()

    if jobs:
        for job in jobs[:10]:
            send_telegram_message(job)
    else:
        send_telegram_message(
            "❌ No matching fresher jobs found in last check."
        )
