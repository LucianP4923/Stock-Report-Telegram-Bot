"""
Deployment and Testing Guide
"""

# Stock Report Bot - Deployment & Testing Guide

## Local Testing Setup

### 1. Database Setup (PostgreSQL)

```bash
# Install PostgreSQL (if not already installed)
# Windows: Download from https://www.postgresql.org/download/windows/
# Mac: brew install postgresql
# Linux: sudo apt-get install postgresql

# Start PostgreSQL service
# Windows: pg_ctl -D "C:\Program Files\PostgreSQL\data" start
# Mac: brew services start postgresql
# Linux: sudo service postgresql start

# Create database
psql -U postgres -c "CREATE DATABASE stock_bot;"

# Verify connection
psql -U postgres -d stock_bot -c "SELECT version();"
```

### 2. Environment Setup

```bash
# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Copy and configure .env file
cp .env.example .env

# Edit .env with your credentials:
# - TELEGRAM_TOKEN: Get from @BotFather on Telegram
# - OPENAI_API_KEY: Get from https://platform.openai.com/api-keys
# - DATABASE_URL: Update with your PostgreSQL credentials
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Database

```bash
python init_db.py
```

You should see:
```
INFO:__main__:Creating database tables...
INFO:src.models.database:Database tables initialized
INFO:__main__:Database tables created successfully
```

### 5. Start the Bot

```bash
python main.py
```

You should see:
```
INFO:root:Starting Stock Report Telegram Bot...
INFO:root:Setting up bot handlers...
INFO:src.bot:Setting up bot handlers...
INFO:root:Bot started and listening for updates...
```

## Testing the Bot

### Test Scenario 1: Upload a Report

1. Send a PDF file to your bot
   - File name should be: `SSI_20260601.pdf`
   - The bot will process and confirm

Expected output in logs:
```
INFO:src.handlers.document_handler:Downloaded file: SSI_20260601.pdf
INFO:src.utils.pdf_processor:Successfully extracted text from ...
INFO:src.utils.embedding:Generating embeddings for X chunks...
INFO:src.handlers.document_handler:Successfully processed report: SSI 2026-06-01
```

### Test Scenario 2: Ask Questions

Send questions to your bot:
- "What is the latest recommendation for SSI?"
- "Summarize today's SSI report"
- "What did SSI report on 2026-06-01?"

Expected behavior:
- Bot responds with relevant information from the report
- Includes source metadata
- Shows response time

### Test Scenario 3: List Reports

Send: `/list_reports`

Expected output:
```
📋 Available Stock Reports:

📊 SSI
  • 2026-06-03 (15 chunks)
  • 2026-06-02 (18 chunks)
  • 2026-06-01 (12 chunks)

Total: 3 reports from 1 ticker
```

### Test Scenario 4: Search Specific Ticker

Send: `/search SSI`

Expected output:
```
📊 Reports for SSI:

📅 2026-06-03
   Type: daily_analysis
   Chunks: 15
   Status: ✅ Processed
```

## Debugging

### Check Database Connection

```python
from config.settings import DATABASE_URL
from src.models.database import SessionLocal

db = SessionLocal()
result = db.execute("SELECT 1")
print("Database connected:", result.fetchone())
db.close()
```

### Check ChromaDB

```python
from src.utils.chromadb_utils import get_or_create_collection

collection = get_or_create_collection()
count = collection.count()
print(f"Documents in ChromaDB: {count}")
```

### Check OpenAI Connection

```python
from src.utils.embedding import get_embedding

text = "Test embedding"
embedding = get_embedding(text)
print(f"Embedding dimension: {len(embedding)}")
```

### View Logs

```bash
# Linux/Mac:
tail -f logs/bot.log

# Windows PowerShell:
Get-Content -Path logs\bot.log -Tail 20 -Wait
```

## Common Issues & Solutions

### Issue: "TELEGRAM_TOKEN environment variable is required"
**Solution**: Check that TELEGRAM_TOKEN is set in .env file

### Issue: "could not connect to database"
**Solution**: 
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify username/password

### Issue: "OpenAI API error"
**Solution**:
- Check OPENAI_API_KEY is set
- Verify API key is valid
- Check account has sufficient credits

### Issue: "No results found in ChromaDB"
**Solution**:
- Ensure PDF was processed (check logs)
- Try uploading a new report
- Check SIMILARITY_THRESHOLD setting

### Issue: "Module not found" errors
**Solution**:
```bash
pip install -r requirements.txt
pip install -e .
```

## Production Deployment

### Using Docker

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Run migrations
RUN python init_db.py

# Start bot
CMD ["python", "main.py"]
```

Build and run:
```bash
docker build -t stock-bot .
docker run --env-file .env stock-bot
```

### Using systemd (Linux)

Create `/etc/systemd/system/stock-bot.service`:

```ini
[Unit]
Description=Stock Report Telegram Bot
After=network.target postgresql.service

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/stock-bot
Environment="PATH=/opt/stock-bot/venv/bin"
ExecStart=/opt/stock-bot/venv/bin/python main.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable stock-bot
sudo systemctl start stock-bot
sudo systemctl status stock-bot
```

## Performance Optimization

### For Large Reports
- Increase `CHUNK_SIZE` in .env (default 1000)
- Adjust `TOP_K_RESULTS` (default 5)
- Enable Redis caching: `REDIS_ENABLED=true`

### For Faster Queries
- Increase `DB_POOL_SIZE` (default 5)
- Add database indexes (already included in models)
- Use ChromaDB persistent storage (enabled by default)

### Monitoring
- Check `logs/bot.log` for performance metrics
- Monitor database with: `SELECT COUNT(*) FROM report_chunks;`
- Monitor ChromaDB size: `collection.count()`

## Backup & Recovery

### Backup Database

```bash
# PostgreSQL backup
pg_dump -U postgres -d stock_bot > stock_bot_backup.sql

# Restore
psql -U postgres -d stock_bot < stock_bot_backup.sql
```

### Backup ChromaDB

```bash
# Simple copy
cp -r chroma_data chroma_data_backup
```

## Scaling

For production with many users:
1. Use load balancer (nginx)
2. Run multiple bot instances
3. Use connection pooling
4. Implement Redis caching
5. Scale database with read replicas

---

For more details, see README.md and SYSTEM_REQUIREMENTS.md
