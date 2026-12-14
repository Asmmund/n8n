# n8n Repository

A collection of n8n workflows, agents, and automation scripts.

## Igor Agent
Senior IT recruiter and career consultant for Anton Ermolenko. Automates job scraping from hh.ru and sends alerts via Slack/Telegram.

### Configuration
- `igor-agent/igor-agent-config.json`: Agent configuration.
- `igor-agent/igor-hh-task.json`: Task settings.
- `igor-agent/run_igor_check.py`: Execution script for job check.

### Secrets Setup
This repository uses environment variables for sensitive credentials to prevent accidental commits.

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and fill in your actual credentials:
   - `SLACK_BOT_TOKEN`, `SLACK_CHANNEL`
   - `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`
3. Ensure `.env` is listed in `.gitignore` (already configured).

### Verification
Run the Igor check script to verify secrets loading:
```bash
cd igor-agent
python3 run_igor_check.py
```
If configured correctly, you will see `OK: secrets loaded`.

## Ollama Qdrant RAG Slack
Automates PDF document processing and insertion into Qdrant vector database for AI-powered knowledge management.
