"""
GETTING_STARTED.md - Step-by-step guide to get the bot running
"""

# Getting Started with Stock Report Bot

## Pre-requisites

### Required Accounts/Services
- [ ] Telegram Bot Token (from @BotFather)
- [ ] OpenAI API Key (from https://platform.openai.com/api-keys)
- [ ] Your Telegram ID (from @userinfobot)
- [ ] PostgreSQL database (local or remote)

### System Requirements
- [ ] Python 3.8 or higher
- [ ] PostgreSQL 12 or higher
- [ ] pip (Python package manager)
- [ ] Git (optional, for version control)

---

## Step 1: Create Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot`
3. Follow the prompts:
   - Enter bot name: e.g., "Stock Report Bot"
   - Enter bot username: e.g., "stock_report_bot_UNIQUE"
4. Copy the **token** you receive (keep it safe!)

Example token format: `123456789:ABCdefGHIjklMNOpqrSTuvwxyzABCdeFGH`

---

## Step 2: Get OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create account
3. Click "Create new secret key"
4. Copy the key (you won't see it again!)

Example format: `sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

## Step 3: Get Your Telegram ID

1. Open Telegram and search for **@userinfobot**
2. Send any message
3. Bot will reply with your ID

Example: `Your user ID: 123456789`

---

## Step 4: Setup PostgreSQL

### On Windows
1. Download PostgreSQL from https://www.postgresql.org/download/windows/
2. Run installer
3. Remember the postgres password you set
4. Complete installation

### On Mac
```bash
brew install postgresql
brew services start postgresql
```

### On Linux
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

### Create Database
```bash
# Start PostgreSQL
psql -U postgres

# In PostgreSQL prompt, create database:
CREATE DATABASE stock_bot;
\q
```

---

## Step 5: Clone/Extract Project

If you have the project as a folder:
```bash
cd stock-report-bot
```

---

## Step 6: Configure Environment

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` file and add your credentials:

   ```env
   # Add your Telegram bot token
   TELEGRAM_TOKEN=your_token_from_botfather

   # Add your Telegram ID
   TELEGRAM_ADMIN_ID=your_telegram_id_from_userinfobot

   # Add your OpenAI API key
   OPENAI_API_KEY=your_openai_api_key

   # Database configuration
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=stock_bot
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   ```

---

## Step 7: Run Setup

```bash
# On Windows
python setup.py

# On Mac/Linux
python3 setup.py
```

The script will:
- Check Python version ✓
- Install dependencies ✓
- Create directories ✓
- Initialize database ✓
- Verify configuration ✓

---

## Step 8: Start the Bot

```bash
# On Windows
python main.py

# On Mac/Linux  
python3 main.py
```

You should see:
```
INFO:root:Starting Stock Report Telegram Bot...
INFO:root:Setting up bot handlers...
INFO:root:Bot started and listening for updates...
```

---

## Step 9: Test the Bot

In Telegram:

1. **Send `/start`** to your bot
   - Should see welcome message

2. **Send `/help`** to your bot
   - Should see help text

3. **Send `/list_reports`** to your bot
   - Should say no reports available

4. **Upload a test PDF**
   - File name: `SSI_20260601.pdf`
   - Bot should process it
   - Should see success message

5. **Ask a question**
   - Message: "What is the latest recommendation for SSI?"
   - Should get answer from the report

---

## Common Issues & Solutions

### Error: "TELEGRAM_TOKEN environment variable is required"
**Solution**: 
1. Check `.env` file has `TELEGRAM_TOKEN=...`
2. Make sure there's no space around `=`
3. Restart bot

### Error: "could not connect to database"
**Solution**:
1. Verify PostgreSQL is running
   ```bash
   psql -U postgres  # Should connect
   ```
2. Check DATABASE_URL in .env
3. Verify credentials are correct

### Error: "OpenAI API error"
**Solution**:
1. Check OPENAI_API_KEY is in .env
2. Verify key from platform.openai.com
3. Check account has credits

### Bot doesn't respond
**Solution**:
1. Check logs: `tail -f logs/bot.log`
2. Verify bot token is correct
3. Check Telegram connection
4. Restart bot

### Error: "Module not found"
**Solution**:
```bash
pip install -r requirements.txt
```

---

## First Use Workflow

### Step 1: Get Your First Report
Create a sample PDF or get a real stock report:
- Name it: `SSI_20260601.pdf`
- Make sure it has text (not just images)

### Step 2: Upload to Bot
1. Open Telegram chat with your bot
2. Send the PDF file
3. Bot will process it
4. Wait for success message

### Step 3: Ask Questions
Try these questions:
- "What is the recommendation for SSI?"
- "Summarize the SSI report"
- "What did the report say?"

### Step 4: List Your Reports
Send: `/list_reports`

---

## What to Try Next

### Test Multiple Reports
1. Create/download multiple reports
2. Name them properly: `TICKER_YYYYMMDD.pdf`
3. Upload each one
4. Ask questions about different tickers

### Test Date Handling
Upload reports for different dates:
- `SSI_20260601.pdf`
- `SSI_20260602.pdf`
- `SSI_20260603.pdf`

Then ask:
- "What is the latest recommendation?"
- "What did SSI say on 2026-06-01?"
- "Compare SSI from 2026-06-01 and 2026-06-03"

### Check Logs
```bash
# View last 20 lines
tail -20 logs/bot.log

# Follow log updates
tail -f logs/bot.log
```

---

## Verification Checklist

- [ ] PostgreSQL running
- [ ] `.env` file configured
- [ ] `setup.py` completed successfully
- [ ] `python main.py` starts without errors
- [ ] `/start` command works
- [ ] `/help` command works
- [ ] `/list_reports` works (initially empty)
- [ ] Can upload PDF
- [ ] PDF processes successfully
- [ ] Can ask questions
- [ ] Bot responds with answers

---

## Key Files Reference

| File | Purpose |
|------|---------|
| `main.py` | Start the bot |
| `.env` | Configuration |
| `setup.py` | Setup script |
| `init_db.py` | Database init |
| `requirements.txt` | Dependencies |
| `logs/bot.log` | Activity log |

---

## Getting Help

### Check Documentation
- README.md - Comprehensive guide
- DEPLOYMENT_GUIDE.md - Advanced setup
- IMPLEMENTATION_SUMMARY.md - Technical details

### Check Logs
```bash
tail -f logs/bot.log
```

### Debug Mode
Edit `.env`:
```env
DEBUG=True
LOG_LEVEL=DEBUG
SQLALCHEMY_ECHO=true
```

---

## Useful Commands

### View Logs
```bash
# Last 20 lines
tail -20 logs/bot.log

# Real-time updates
tail -f logs/bot.log

# Filter errors
grep ERROR logs/bot.log
```

### Manage Database
```bash
# Connect to database
psql -U postgres -d stock_bot

# List tables
\dt

# Query reports
SELECT * FROM stock_reports;

# Exit
\q
```

### Python Debugging
```bash
# Python interactive shell
python3

# Test imports
from config.settings import TELEGRAM_TOKEN
print(TELEGRAM_TOKEN)

# Test database
from src.models.database import SessionLocal
db = SessionLocal()
print(db.execute("SELECT 1").fetchone())
```

---

## Stopping the Bot

### Normal Stop
```
Ctrl + C
```

### In Logs
```
KeyboardInterrupt
Bot stopped by user
```

---

## Next Steps

1. ✅ Follow this guide to get bot running
2. 📚 Read README.md for full documentation
3. 🚀 Deploy to production (see DEPLOYMENT_GUIDE.md)
4. 📊 Upload your actual stock reports
5. 💡 Customize for your needs

---

## Support & Troubleshooting

**Still having issues?**

1. Check all prerequisites are installed
2. Review logs in `logs/bot.log`
3. Verify all `.env` settings
4. Try restarting PostgreSQL
5. Try reinstalling: `pip install -r requirements.txt`

For more details, see:
- DEPLOYMENT_GUIDE.md
- IMPLEMENTATION_SUMMARY.md
- README.md

---

**Enjoy your Stock Report Bot! 🎉**
