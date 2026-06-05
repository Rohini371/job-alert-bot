import os
import requests
from bs4 import BeautifulSoup

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = "1463828685"

SEARCH_URLS = [
    "https://www.linkedin.com/jobs/search/?keywords=python%20developer%20fresher&location=Bengaluru",
    "https://www.linkedin.com/jobs/search/?keywords=backend%20developer%20fresher&location=Bengaluru",
    "https://www.linkedin.com/jobs/search/?keywords=software%20engineer%20graduate&location=Bengaluru",
    "https://www.naukri.com/python-developer-fresher-jobs-in-bangalore",
    "https://wellfound.com/jobs"
]

KEYWORDS = [
    "python",
    "django",
    "backend",
    "software engineer",
    "associate engineer",
    "graduate engineer trainee",
    "developer",
    "sde"
]

EXCLUDE = [
    "2 years",
    "3 years",
    "senior",
    "lead",
    "manager",
    "react",
    "frontend",
    "testing",
    "support"
]


def send_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": text,
            "disable_web_page_preview": True
        }
    )


def scrape_jobs():
    jobs = []

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    for url in SEARCH_URLS:
        try:
            response = requests.get(url, headers=headers, timeout=20)
            soup = BeautifulSoup(response.text, "html.parser")

            links = soup.find_all("a", href=True)

            for link in links:
                href = link["href"]
                text = link.get_text(strip=True).lower()

                if any(k in text for k in KEYWORDS):
                    if not any(e in text for e in EXCLUDE):
                        if "job" in href or "career" in href:
                            jobs.append((text[:80], href))

        except Exception:
            continue

    return jobs[:10]


if __name__ == "__main__":
    jobs = scrape_jobs()

    if jobs:
        send_telegram(f"🚀 Found {len(jobs)} matching fresher jobs")

        for title, link in jobs:
            send_telegram(
                f"💼 {title}\n\n🔗 Apply: {link}"
            )
    else:
        send_telegram(
            "❌ No matching fresher jobs found in last check."
        )
