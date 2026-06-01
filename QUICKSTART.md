# Stock Report Telegram Bot - Quick Start Guide

## Prerequisites

- Python 3.10 or higher
- PostgreSQL (optional, can use SQLite for development)
- Telegram Bot Token (get from [@BotFather](https://t.me/botfather))
- Git

## Installation Steps

### 1. Clone or Extract Project
```bash
cd stock-report-bot
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy example configuration
cp .env.example .env

# Edit .env with your settings
# Required:
# - TELEGRAM_TOKEN=your_bot_token
# - TELEGRAM_ADMIN_ID=your_user_id
```

### 5. Initialize Database
```bash
# For SQLite (development)
python -c "from src.models.database import init_db; init_db()"

# For PostgreSQL (production)
# Update DATABASE_URL in .env first
python -c "from src.models.database import init_db; init_db()"
```

### 6. Run the Bot
```bash
python main.py
```

The bot should start and show:
```
Starting Stock Report Telegram Bot...
INFO:root:Bot started and listening for updates...
```

## First Test

1. Open Telegram and find your bot
2. Send `/start` to begin
3. Send `/help` to see available commands
4. Try sending a test PDF file

## Docker Deployment (Optional)

### Run with Docker Compose
```bash
# Copy environment file
cp .env.example .env
# Edit .env with your settings

# Build and run containers
docker-compose up -d

# Check logs
docker-compose logs -f bot

# Stop containers
docker-compose down
```

### Access Services
- Bot: Running in container (no direct access needed)
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

## Development Workflow

### Running Tests
```bash
pytest tests/
pytest tests/ -v  # Verbose
pytest tests/ --cov=src  # With coverage
```

### Code Style
```bash
# Format code
black src/ config/ tests/

# Check for issues
flake8 src/ config/ tests/
pylint src/
```

### Adding New Features

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes
3. Write tests: `tests/test_your_feature.py`
4. Run tests: `pytest`
5. Format code: `black .`
6. Commit and push

## Troubleshooting

### Bot doesn't respond
- Check if TELEGRAM_TOKEN is correct in .env
- Verify token with @BotFather
- Check internet connection

### PDF upload fails
- Ensure file is valid PDF
- Check file size (max 50MB)
- Verify uploads/ directory has write permissions

### Database errors
- For PostgreSQL: verify connection string
- For SQLite: check file permissions
- Run: `python -c "from src.models.database import init_db; init_db()"`

### Import errors
- Verify virtual environment is activated
- Run: `pip install -r requirements.txt` again
- Check Python version >= 3.10

## Project Structure

```
stock-report-bot/
├── src/
│   ├── bot.py              # Main bot setup
│   ├── handlers/           # Command handlers
│   │   ├── command_handler.py
│   │   ├── document_handler.py
│   │   ├── query_handler.py
│   │   └── error_handler.py
│   ├── utils/              # Utilities
│   │   ├── pdf_processor.py
│   │   ├── text_extractor.py
│   │   ├── search_engine.py
│   │   └── validators.py
│   └── models/             # Database models
│       ├── database.py
│       ├── report_model.py
│       └── user_model.py
├── config/                 # Configuration
│       ├── settings.py
│       └── logging_config.py
├── tests/                  # Unit tests
├── uploads/                # Uploaded PDFs
├── .env                    # Configuration (create from .env.example)
├── requirements.txt        # Dependencies
├── main.py                 # Entry point
├── Dockerfile             # Container config
└── docker-compose.yml     # Multi-container setup
```

## Next Steps

1. **Implement PDF Processing**
   - Enhance `pdf_processor.py` with advanced text extraction
   - Add support for tables and images

2. **Improve Search**
   - Integrate FAISS for semantic search
   - Add synonym matching
   - Implement fuzzy search

3. **Add Features**
   - Report comparison
   - Automated report alerts
   - Web dashboard for analytics

4. **Optimize Performance**
   - Add caching with Redis
   - Optimize database queries
   - Implement pagination

5. **Deployment**
   - Set up CI/CD pipeline
   - Configure monitoring and alerts
   - Plan scaling strategy

## Documentation

- [SYSTEM_REQUIREMENTS.md](SYSTEM_REQUIREMENTS.md) - Detailed system requirements
- [README.md](README.md) - Project overview
- [config/settings.py](config/settings.py) - Configuration options

## Support

For issues or questions:
1. Check troubleshooting section above
2. Review logs in `logs/bot.log`
3. Check test output: `pytest -v`
4. Create an issue on GitHub

## License

MIT License - See LICENSE file for details
