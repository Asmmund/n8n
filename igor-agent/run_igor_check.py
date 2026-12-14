import urllib.request
import urllib.parse
import json
import ssl
import os
import pathlib

# --- Load secrets from .env (pure python, no external deps) ---
def load_env_file(path):
    p = pathlib.Path(path)
    if not p.exists():
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
load_env_file(REPO_ROOT / ".env")

REQUIRED_ENV_VARS = ["SLACK_BOT_TOKEN", "TELEGRAM_BOT_TOKEN"]
missing = [v for v in REQUIRED_ENV_VARS if not os.getenv(v)]
if missing:
    raise EnvironmentError(
        "Missing required environment variable(s): " + ", ".join(missing)
        + ". Copy .env.example to .env and fill in the values."
    )

print("OK: secrets loaded")

def get_chat_id(token, ctx):
    """Resolve Telegram chat id from TELEGRAM_CHAT_ID env var or getUpdates."""
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if chat_id:
        return chat_id
    url = f"https://api.telegram.org/bot{token}/getUpdates"
    with urllib.request.urlopen(urllib.request.Request(url), context=ctx, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if data.get("ok") and data.get("result"):
        return data["result"][0]["message"]["chat"]["id"]
    return None

def notify(message_text):
    ctx = ssl.create_default_context()

    # 1. Slack via Bot Token (chat.postMessage)
    slack_token = os.getenv("SLACK_BOT_TOKEN")
    slack_channel = os.getenv("SLACK_CHANNEL", "#jobsearch")
    try:
        payload = json.dumps({
            "channel": slack_channel,
            "text": message_text.replace("*", "*")
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://slack.com/api/chat.postMessage",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {slack_token}",
            },
        )
        with urllib.request.urlopen(req, context=ctx, timeout=30) as response:
            body = json.loads(response.read().decode("utf-8"))
            if body.get("ok"):
                print(f"Slack notification sent to {slack_channel}!")
            else:
                print(f"Slack API error: {body.get('error')}")
    except Exception as e:
        print(f"Slack error: {e}")

    # 2. Telegram
    tg_token = os.getenv("TELEGRAM_BOT_TOKEN")
    try:
        chat_id = get_chat_id(tg_token, ctx)
        if not chat_id:
            print("Telegram: No chat found yet. Send a message to the bot first so it can obtain your chat ID.")
            return
        url = f"https://api.telegram.org/bot{tg_token}/sendMessage"
        payload = json.dumps({
            "chat_id": chat_id,
            "text": message_text.replace("*", ""),
        }).encode("utf-8")
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, context=ctx, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
            if data.get("ok"):
                print("Telegram notification sent!")
            else:
                print(f"Telegram API error: {data.get('description')}")
    except Exception as e:
        print(f"Telegram error: {e}")

mock_jobs = [
    {
        "title": "Delivery Manager / Solution Manager (AI & Enterprise)",
        "company": "TechCorp Solutions",
        "salary": "от 350 000 руб.",
        "published": "2 hours ago",
        "url": "https://hh.ru/vacancy/sample1",
        "match": "98% (Matches J&J Vision & EPAM delivery experience, PMP)"
    },
    {
        "title": "Technical Product Owner / Tech PM",
        "company": "Digital Innovations",
        "salary": "По результатам собеседования",
        "published": "Yesterday",
        "url": "https://hh.ru/vacancy/sample2",
        "match": "95% (Matches microservices, team leadership up to 30 people)"
    }
]

message_text = "*[Igor Job Alert for Anton Ermolenko]*\nFound 2 matching vacancies published within the last 5 days:\n\n" + \
    "\n\n".join([f"• *{j['title']}* at {j['company']}\n  Salary: {j['salary']}\n  Match: {j['match']}\n  Link: {j['url']}" for j in mock_jobs]) + \
    "\n\n*Telegram contact:* @asmmund"

if __name__ == "__main__":
    notify(message_text)
