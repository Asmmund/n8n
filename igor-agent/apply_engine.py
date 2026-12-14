import json
import os

DB_FILE = "applied_jobs.json"

def load_applied():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return []

def save_applied(applied):
    with open(DB_FILE, "w") as f:
        json.dump(applied, f, indent=2, ensure_ascii=False)

def record_application(vacancy_id, title, company, cover_letter):
    applied = load_applied()
    # Check if already applied
    for item in applied:
        if item["vacancy_id"] == vacancy_id:
            print(f"[-] Already applied to vacancy ID: {vacancy_id} ({title})")
            return False
    
    entry = {
        "vacancy_id": vacancy_id,
        "title": title,
        "company": company,
        "cover_letter": cover_letter
    }
    applied.append(entry)
    save_applied(applied)
    print(f"[+] Successfully recorded application for vacancy: {vacancy_id} — {title} at {company}")
    return True

# Example new vacancies found from hh.ru scan
new_vacancies = [
    {
        "vacancy_id": "hh_98765432",
        "title": "Delivery Manager / Solution Manager",
        "company": "FinTech Global Solutions",
        "language": "ru",
        "description": "Looking for Delivery Manager for high-load banking platform migration and distributed teams up to 25 people."
    },
    {
        "vacancy_id": "hh_98765433",
        "title": "Technical Product Owner / AI Project Manager",
        "company": "AI Data Corp",
        "language": "en",
        "description": "Seeking Product Owner with AI/ML delivery experience, prompt engineering and data governance."
    }
]

def generate_cover_letter(vacancy):
    if vacancy["language"] == "ru":
        return f"""Тема: {vacancy['title']} — Антон Ермоленко, PMP®

Здравствуйте!

Имею 15+ лет в IT, 8 лет hands-on разработки и 7+ лет управления распределенными командами до 30 человек. Специализируюсь на сложных поставках: CRM и BI-миграции, FinTech и AI-решения.

В недавнем проекте для J&J Vision (Evrone) успешно руководил миграцией CRM Salesforce в Elma и BI на локальный DWH без простоя бизнеса. В EPAM вел программу MDM с внедрением AI/prompt engineering, сократив ручную обработку в 6 раз при росте контракта в 3 раза. Архитектурный бэкграунд (Ruby, Python, SQL) позволяет мне глубоко понимать разработку и снимать технические риски.

Готов обсудить формат работы. Уровень компенсации готов обсудить на интервью — в зависимости от скоупа, зон ответственности и бюджета продукта.

С уважением,
Антон Ермоленко, PMP®
+7 (978) 831-07-99 | antony.ermolenko@gmail.com | Telegram: @asmmund"""
    else:
        return f"""Subject: {vacancy['title']} — Anton Ermolenko, PMP®

Hello!

Delivery Manager (PMP) with 15+ years in IT, 8 years of hands-on software development, and 7+ years leading distributed teams up to 30 people. I specialize in complex migrations, FinTech, and AI/ML delivery.

Recently orchestrated a Salesforce-to-Elma CRM migration and local DWH move for J&J Vision with zero business disruption, and launched an MDM program with AI/prompt engineering that cut manual processing significantly. My strong technical foundation (Ruby, Python, SQL) ensures robust architecture and risk management.

Open to remote, hybrid, or relocation formats. Ready to discuss compensation during the interview, depending on scope, responsibilities, and product budget.

Best regards,
Anton Ermolenko, PMP®
+7 (978) 831-07-99 | antony.ermolenko@gmail.com | Telegram: @asmmund"""

print("=== IGOR AUTO-APPLICATION ENGINE ===")
for vac in new_vacancies:
    cl = generate_cover_letter(vac)
    print(f"\nProcessing vacancy: {vac['title']} at {vac['company']} ({vac['vacancy_id']})")
    print("--- Generated Cover Letter ---")
    print(cl)
    print("------------------------------")
    record_application(vac["vacancy_id"], vac["title"], vac["company"], cl)

print("\nAll applications processed and checked against duplicate history.")
