import os
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = "1463828685"

SEEN_FILE = "seen_jobs.json"

SEARCH_TERMS = [
    "site:careers* python developer fresher Bangalore",
    "site:jobs* backend developer fresher Bangalore",
    "site:careers* software engineer graduate Bangalore",
    "site:careers* associate software engineer Bangalore",
    "site:careers* graduate engineer trainee software Bangalore",
    "python developer remote fresher jobs",
    "backend engineer remote fresher jobs",
    "django developer fresher Bangalore jobs",
]

INCLUDE_KEYWORDS = [
    "python",
    "django",
    "backend",
    "software engineer",
    "associate software engineer",
    "graduate engineer trainee",
    "sde",
    "api",
    "linux",
    "developer",
]

EXCLUDE_KEYWORDS = [
    "2+ years",
    "3+ years",
    "senior",
    "lead",
    "manager",
    "react",
    "angular",
    "frontend",
    "support",
    "testing",
    "qa",
    "java developer"
]


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "disable_web_page_preview": True
    }

    requests.post(url, json=payload)


def load_seen_jobs():
    try:
        with open(SEEN_FILE, "r") as f:
            return set(json.load(f))
    except:
        return set()


def save_seen_jobs(seen_jobs):
    with open(SEEN_FILE, "w") as f:
        json.dump(list(seen_jobs), f)


def google_search(query):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    url = f"https://www.google.com/search?q={query.replace(' ', '+')}&num=10"

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    links = []

    for a in soup.find_all("a"):
        href = a.get("href")

        if href and "/url?q=" in href:
            link = href.split("/url?q=")[1].split("&")[0]

            if "google" not in link:
                links.append(link)

    return links


def is_valid_job(link):
    text = link.lower()

    if any(x in text for x in EXCLUDE_KEYWORDS):
        return False

    if any(k in text for k in INCLUDE_KEYWORDS):
        return True

    return False


def search_jobs():
    jobs = []
    seen_jobs = load_seen_jobs()

    for query in SEARCH_TERMS:
        try:
            results = google_search(query)

            for link in results:
                if link in seen_jobs:
                    continue

                if not is_valid_job(link):
                    continue

                jobs.append(link)
                seen_jobs.add(link)

        except Exception:
            continue

    save_seen_jobs(seen_jobs)

    return jobs


if __name__ == "__main__":
    jobs = search_jobs()

    if jobs:
        send_telegram_message(
            f"🚀 Found {len(jobs)} matching fresher jobs:\n"
        )

        for job in jobs[:10]:
            send_telegram_message(
                f"💼 Job Match Found\n\n"
                f"🔗 Apply: {job}"
            )

    else:
        send_telegram_message(
            "❌ No matching fresher jobs found in last check."
        )
