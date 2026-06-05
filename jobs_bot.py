
import os, time, requests

BOT_TOKEN=os.getenv("BOT_TOKEN")
CHAT_ID="1463828685"

def send(msg):
    url=f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url,json={"chat_id":CHAT_ID,"text":msg})

if __name__=="__main__":
    send("✅ Job alert bot deployed. Hourly search configured.")
