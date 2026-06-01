# Project Structure Summary

## 📁 Complete Directory Tree

```
stock-report-bot/
│
├── 📄 SYSTEM_REQUIREMENTS.md      # Detailed system requirements & specifications
├── 📄 README.md                   # Project overview & features
├── 📄 QUICKSTART.md              # Quick start guide for setup
├── 📄 API_REFERENCE.md           # API documentation & data models
├── 📄 DEVELOPMENT.md             # Development guide & architecture
├── 📄 LICENSE                    # MIT License
├── 📄 requirements.txt           # Python package dependencies
├── 📄 .env.example               # Environment variables template
├── 📄 .gitignore                 # Git ignore patterns
├── 📄 Dockerfile                 # Docker container definition
├── 📄 docker-compose.yml         # Multi-container orchestration
├── 📄 pytest.ini                 # Pytest configuration
├── 📄 main.py                    # Application entry point
│
├── 📁 config/                    # Configuration & settings
│   ├── __init__.py
│   ├── settings.py               # Main configuration (loads from .env)
│   └── logging_config.py         # Logging setup
│
├── 📁 src/                       # Main application code
│   ├── __init__.py
│   ├── bot.py                    # Bot setup & handler registration
│   │
│   ├── handlers/                 # Telegram command/message handlers
│   │   ├── __init__.py
│   │   ├── command_handler.py    # /start, /help, /list_reports, /search
│   │   ├── document_handler.py   # PDF upload handling
│   │   ├── query_handler.py      # User question processing
│   │   └── error_handler.py      # Global error handling
│   │
│   ├── utils/                    # Utility functions & business logic
│   │   ├── __init__.py
│   │   ├── pdf_processor.py      # PDF text extraction & chunking
│   │   ├── text_extractor.py     # Text cleaning & processing
│   │   ├── search_engine.py      # Full-text & semantic search
│   │   └── validators.py         # Input validation & sanitization
│   │
│   └── models/                   # Database models & ORM
│       ├── __init__.py
│       ├── database.py           # SQLAlchemy setup & session management
│       ├── report_model.py       # Report database model
│       └── user_model.py         # User & QueryLog models
│
├── 📁 tests/                     # Unit & integration tests
│   ├── __init__.py
│   ├── test_pdf_processor.py    # PDF processing tests
│   ├── test_search_engine.py    # Search functionality tests
│   └── test_handlers.py         # Handler tests
│
├── 📁 uploads/                   # Uploaded PDF files (git ignored)
│   └── .gitkeep
│
└── 📁 logs/                      # Application logs (git ignored)
    └── .gitkeep
```

---

## 📊 Module Dependencies

### Core Dependencies
```
telegram.ext (python-telegram-bot)
    ↓
src/bot.py
    ├─→ src/handlers/*
    │   ├─→ src/utils/*
    │   └─→ src/models/database.py
    │
    └─→ config/logging_config.py
```

### Handler Dependencies
```
command_handler.py
    ├─→ src/utils/validators.py
    └─→ src/models/database.py

document_handler.py
    ├─→ config/settings.py
    ├─→ src/utils/pdf_processor.py
    ├─→ src/utils/validators.py
    └─→ src/models/database.py

query_handler.py
    ├─→ src/utils/text_extractor.py
    ├─→ src/utils/search_engine.py
    └─→ src/models/database.py
```

---

## 🔧 Configuration Files

| File | Purpose |
|------|---------|
| `.env` | Runtime configuration (create from .env.example) |
| `requirements.txt` | Python package dependencies |
| `pytest.ini` | Test framework configuration |
| `Dockerfile` | Container image definition |
| `docker-compose.yml` | Multi-container setup |
| `.gitignore` | Git ignore patterns |

---

## 📚 Documentation Files

| File | Content |
|------|---------|
| `SYSTEM_REQUIREMENTS.md` | Detailed requirements & specifications |
| `README.md` | Project overview & features |
| `QUICKSTART.md` | Quick start guide |
| `API_REFERENCE.md` | API documentation & data models |
| `DEVELOPMENT.md` | Architecture & development guide |
| `LICENSE` | MIT License |

---

## 🚀 Getting Started

### Quick Setup (5 minutes)
```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env with your TELEGRAM_TOKEN

# 4. Initialize database
python -c "from src.models.database import init_db; init_db()"

# 5. Run bot
python main.py
```

### Using Docker (1 minute)
```bash
docker-compose up -d
```

---

## 📋 File Purpose Reference

### Entry Points
- **main.py** - Start the bot application
- **Dockerfile** - Build container image
- **requirements.txt** - Install dependencies

### Bot Logic
- **src/bot.py** - Bot initialization & handler setup
- **src/handlers/** - Command/message processing
- **src/utils/** - Business logic & utilities
- **src/models/** - Database models & ORM

### Configuration
- **config/settings.py** - Load configuration from .env
- **config/logging_config.py** - Set up logging

### Data Storage
- **uploads/** - Stored PDF files
- **logs/** - Application logs
- **sqlite database** - Local data (development)

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_handlers.py

# Run in verbose mode
pytest -v
```

---

## 🐳 Docker Commands

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f bot

# Stop services
docker-compose down

# Remove volumes (careful!)
docker-compose down -v
```

---

## 📝 Key Files to Edit

### Adding New Commands
Edit: `src/handlers/command_handler.py` and `src/bot.py`

### Customizing PDF Processing
Edit: `src/utils/pdf_processor.py`

### Changing Search Behavior
Edit: `src/utils/search_engine.py`

### Adding Database Models
Edit: `src/models/report_model.py` or `src/models/user_model.py`

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Bot responds to `/start`
- [ ] `/help` shows commands
- [ ] PDF upload works
- [ ] Questions can be asked
- [ ] Logs appear in `logs/bot.log`
- [ ] Database is initialized
- [ ] Tests pass: `pytest`

---

## 🔗 Quick Links

| Item | Location |
|------|----------|
| System Spec | [SYSTEM_REQUIREMENTS.md](SYSTEM_REQUIREMENTS.md) |
| Quick Start | [QUICKSTART.md](QUICKSTART.md) |
| API Docs | [API_REFERENCE.md](API_REFERENCE.md) |
| Architecture | [DEVELOPMENT.md](DEVELOPMENT.md) |
| Bot Commands | `src/handlers/command_handler.py` |
| Configuration | `config/settings.py` |
| Models | `src/models/` |

---

**Project**: Stock Report Telegram Bot  
**Version**: 1.0.0  
**Python**: 3.10+  
**License**: MIT  
**Last Updated**: June 2024
