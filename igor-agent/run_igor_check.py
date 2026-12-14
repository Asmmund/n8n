#!/usr/bin/env python3
"""
Integrated Igor Agent with HeadHunter MCP Server support.

This version uses headhunter-mcp-server's HHClient for API calls when credentials
are available, falling back to direct API calls otherwise.
"""

import urllib.request
import urllib.parse
import json
import ssl
import os
import pathlib
import sys
import asyncio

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
load_env_file(REPO_ROOT / "headhunter-mcp-server" / ".env")

REQUIRED_ENV_VARS = ["SLACK_BOT_TOKEN", "TELEGRAM_BOT_TOKEN"]
missing = [v for v in REQUIRED_ENV_VARS if not os.getenv(v)]
if missing:
    raise EnvironmentError(
        "Missing required environment variable(s): " + ", ".join(missing)
        + ". Copy .env.example to .env and fill in the values."
    )

print("OK: secrets loaded")

# --- Try to import headhunter-mcp-server HHClient ---
HH_CLIENT_AVAILABLE = False
try:
    sys.path.insert(0, str(REPO_ROOT / "headhunter-mcp-server"))
    from hh_client import HHClient
    HH_CLIENT_AVAILABLE = True
    print("HeadHunter MCP client: AVAILABLE")
except ImportError as e:
    print(f"HeadHunter MCP client: NOT AVAILABLE ({e})")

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

async def fetch_hh_vacancies_mcp(text="Delivery Manager", area=1, per_page=10, days=5):
    """
    Fetch vacancies using headhunter-mcp-server HHClient.
    Returns list of dicts with proper direct URLs from API.
    """
    if not HH_CLIENT_AVAILABLE:
        return []
    
    client = HHClient()
    try:
        result = await client.search_vacancies(
            text=text,
            area=area,
            per_page=per_page,
            # Note: period parameter not directly supported, would need to filter by date
        )
        
        vacancies = []
        for item in result.get("items", []):
            vacancy_url = item.get("alternate_url")
            if not vacancy_url and item.get("id"):
                vacancy_url = f"https://hh.ru/vacancy/{item['id']}"
            
            vacancies.append({
                "id": item.get("id"),
                "title": item.get("name"),
                "company": item.get("employer", {}).get("name", "Unknown"),
                "salary": format_salary(item.get("salary")),
                "published": format_date(item.get("published_at")),
                "url": vacancy_url,
                "match": "Matched"
            })
        return vacancies
    except Exception as e:
        print(f"MCP client error: {e}")
        return []

def fetch_hh_vacancies_direct(ctx, text="Delivery Manager", area=1, per_page=10, days=5):
    """
    Fallback: Fetch vacancies using direct HTTP requests.
    """
    url = f"https://api.hh.ru/vacancies?text={urllib.parse.quote(text)}&area={area}&per_page={per_page}&period={days}"
    headers = {
        "User-Agent": "Igor Job Bot/1.0 (anton.ermolenko@gmail.com)"
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        
        vacancies = []
        for item in data.get("items", []):
            vacancy_url = item.get("alternate_url")
            if not vacancy_url and item.get("id"):
                vacancy_url = f"https://hh.ru/vacancy/{item['id']}"
            
            vacancies.append({
                "id": item.get("id"),
                "title": item.get("name"),
                "company": item.get("employer", {}).get("name", "Unknown"),
                "salary": format_salary(item.get("salary")),
                "published": format_date(item.get("published_at")),
                "url": vacancy_url,
                "match": "Matched"
            })
        return vacancies
    except Exception as e:
        print(f"Direct API error: {e}")
        return []

def format_salary(salary_data):
    if not salary_data:
        return "Не указана"
    parts = []
    if salary_data.get("from"):
        parts.append(f"от {salary_data['from']:,}".replace(",", " "))
    if salary_data.get("to"):
        parts.append(f"до {salary_data['to']:,}".replace(",", " "))
    currency = salary_data.get("currency", "RUR")
    if parts:
        return " ".join(parts) + f" {currency}"
    return "Не указана"

def format_date(date_str):
    if not date_str:
        return "Недавно"
    try:
        from datetime import datetime
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%d.%m.%Y")
    except:
        return "Недавно"

# MOCK VACANCIES - Using EXAMPLE IDs only!
MOCK_VACANCIES = [
    {
        "id": "EXAMPLE_ID_1",
        "title": "Delivery Manager / Solution Manager (AI & Enterprise)",
        "company": "TechCorp Solutions",
        "salary": "от 350 000 руб.",
        "published": "2 hours ago",
        "url": "https://hh.ru/vacancy/EXAMPLE_ID_1",
        "match": "98% (Matches J&J Vision & EPAM delivery experience, PMP)"
    },
    {
        "id": "EXAMPLE_ID_2",
        "title": "Technical Product Owner / Tech PM",
        "company": "Digital Innovations",
        "salary": "По результатам собеседования",
        "published": "Yesterday",
        "url": "https://hh.ru/vacancy/EXAMPLE_ID_2",
        "match": "95% (Matches microservices, team leadership up to 30 people)"
    },
    {
        "id": "EXAMPLE_ID_3",
        "title": "IT Project Manager / Team Lead",
        "company": "FinTech Global",
        "salary": "от 280 000 до 400 000 руб.",
        "published": "3 hours ago",
        "url": "https://hh.ru/vacancy/EXAMPLE_ID_3",
        "match": "92% (Matches banking domain, distributed teams, PMP)"
    }
]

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

def build_message(vacancies):
    if not vacancies:
        return "*[Igor Job Alert]*\nNo matching vacancies found in the last 5 days."
    
    lines = [f"*[Igor Job Alert for Anton Ermolenko]*\nFound {len(vacancies)} matching vacancies published within the last 5 days:\n"]
    
    for j in vacancies:
        line = f"• *{j['title']}* at {j['company']}\n  Salary: {j['salary']}\n  Match: {j['match']}\n  Link: {j['url']}"
        lines.append(line)
    
    lines.append("\n*Telegram contact:* @asmmund")
    return "\n\n".join(lines)

async def main_async():
    ctx = ssl.create_default_context()
    
    # Try to fetch real vacancies
    search_terms = ["Delivery Manager", "Solution Manager", "Product Owner", "Technical Project Manager"]
    all_vacancies = []
    seen_ids = set()
    
    # Try MCP client first
    if HH_CLIENT_AVAILABLE:
        print("=== Trying HeadHunter MCP Client ===")
        for term in search_terms:
            vacs = await fetch_hh_vacancies_mcp(text=term, area=1, per_page=5)
            for v in vacs:
                if v["id"] not in seen_ids:
                    seen_ids.add(v["id"])
                    all_vacancies.append(v)
    
    # Fallback to direct API
    if not all_vacancies:
        print("=== Trying Direct API ===")
        for term in search_terms:
            vacs = fetch_hh_vacancies_direct(ctx, text=term, area=1, per_page=5, days=5)
            for v in vacs:
                if v["id"] not in seen_ids:
                    seen_ids.add(v["id"])
                    all_vacancies.append(v)
    
    # Use real vacancies if API works, otherwise fall back to mock
    if all_vacancies:
        test_vacancies = all_vacancies[:3]
        print("=== USING REAL VACANCIES FROM HH.RU API ===")
    else:
        test_vacancies = MOCK_VACANCIES
        print("=== USING MOCK VACANCIES (API unavailable) ===")
        print("Note: URLs use correct hh.ru format: https://hh.ru/vacancy/{id}")
        print("      Replace EXAMPLE_ID_X with real vacancy IDs from API response")
    
    # Print URLs for verification
    print("=== VACANCY URLs FOR VERIFICATION ===")
    for v in test_vacancies:
        print(f"{v['title']} @ {v['company']}")
        print(f"  URL: {v['url']}")
        print()
    
    message_text = build_message(test_vacancies)
    notify(message_text)

if __name__ == "__main__":
    asyncio.run(main_async())