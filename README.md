# Stock Report Telegram Bot

A powerful Telegram chatbot that answers questions based on daily stock analysis reports uploaded as PDF files. The bot only uses information extracted from uploaded reports and never generates external information.

## 🎯 Features

- 📄 **PDF Upload & Processing**: Automatically extract and process stock analysis reports
- 🔍 **Intelligent Search**: Find relevant information using vector embeddings and semantic search
- 💬 **Context-Aware Responses**: Answer questions using only information from reports
- 🗓️ **Date-Aware Queries**: Automatically detect dates and use the latest reports
- 📊 **Report Management**: Organize and track multiple stock reports
- ⚡ **Fast Retrieval**: Optimized search using ChromaDB with metadata filtering
- 🔐 **Database Support**: PostgreSQL with persistent storage

## 📋 System Architecture

```
Telegram User
    ↓
Telegram Bot
    ↓
FastAPI Backend (if used)
    ↓
Question Parser (ticker + date detection)
    ↓
    ├→ PostgreSQL (metadata lookup)
    ├→ ChromaDB (vector search with filtering)
    └→ OpenAI API (answer generation)
    ↓
Telegram Response
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- OpenAI API Key
- Telegram Bot Token

### Installation

1. **Clone/Setup the project**
```bash
cd stock-report-bot
```

2. **Create environment file**
```bash
cp .env.example .env
```

3. **Configure .env file**
Edit `.env` with your settings:
```env
# Telegram
TELEGRAM_TOKEN=your_bot_token
TELEGRAM_ADMIN_ID=your_admin_id

# OpenAI
OPENAI_API_KEY=your_openai_key

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/stock_bot
```

4. **Run setup script**
```bash
python setup.py
```

This will:
- Check Python version
- Install dependencies
- Create necessary directories
- Initialize the database
- Verify configuration

5. **Start the bot**
```bash
python main.py
```

## 📖 Usage

### For Users

#### Upload a Report
1. Send a PDF file to the bot
2. The file should be named: `TICKER_YYYYMMDD.pdf`
   - Example: `SSI_20260601.pdf`
3. The bot will process and store the report

#### Ask Questions
Send any question about the reports:
- "What is the latest recommendation for SSI?"
- "Summarize today's VND report"
- "What did the SSI report say on 2026-06-01?"
- "Compare SSI reports from 2026-06-01 and 2026-06-03"

#### Available Commands
- `/start` - Start the bot
- `/help` - Show help information
- `/list_reports` - List all available reports
- `/search [TICKER]` - Search for specific stock reports

### For Developers

#### Project Structure
```
stock-report-bot/
├── main.py                  # Entry point
├── requirements.txt         # Python dependencies
├── setup.py                # Setup script
├── init_db.py              # Database initialization
├── config/
│   ├── settings.py         # Configuration
│   ├── logging_config.py   # Logging setup
│   └── __init__.py
├── src/
│   ├── bot.py              # Bot setup and handlers
│   ├── models/
│   │   ├── database.py     # SQLAlchemy setup
│   │   ├── models.py       # Database models
│   │   └── __init__.py
│   ├── handlers/
│   │   ├── command_handler.py    # /start, /help, etc.
│   │   ├── document_handler.py   # PDF uploads
│   │   ├── query_handler.py      # Question handling
│   │   ├── error_handler.py      # Error handling
│   │   └── __init__.py
│   └── utils/
│       ├── pdf_processor.py      # PDF extraction
│       ├── chromadb_utils.py     # Vector DB operations
│       ├── embedding.py          # Embedding generation
│       ├── query_parser.py       # Query parsing
│       ├── llm.py                # LLM integration
│       ├── db_operations.py      # Database operations
│       └── __init__.py
├── uploads/                # Uploaded PDF files
├── logs/                   # Application logs
└── chroma_data/           # Vector database files
```

#### Key Components

**PDF Processor** (`src/utils/pdf_processor.py`)
- Extract text from PDFs
- Extract metadata (ticker, date) from filename
- Split text into chunks with overlap
- Calculate file hash for deduplication

**Embeddings** (`src/utils/embedding.py`)
- Generate embeddings using OpenAI API
- Batch processing for efficiency
- Cache embeddings in ChromaDB

**ChromaDB Integration** (`src/utils/chromadb_utils.py`)
- Store document embeddings
- Metadata filtering (ticker, date)
- Semantic search with similarity scoring

**Query Parser** (`src/utils/query_parser.py`)
- Extract ticker from query
- Detect date (or use latest)
- Detect query type (summary, recommendation, etc.)

**LLM Integration** (`src/utils/llm.py`)
- Generate answers using GPT-4
- Build context from search results
- Ensure answers only use report content

**Database Models** (`src/models/models.py`)
- `StockReport`: Report metadata with unique constraint (ticker, date)
- `ReportChunk`: Text chunks with embeddings
- `UserQuery`: Query history and answers

## 🔧 Configuration

All settings are in `config/settings.py` and environment variables:

### Database
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=stock_bot
DB_USER=postgres
DB_PASSWORD=password
DATABASE_URL=postgresql://postgres:password@localhost:5432/stock_bot
```

### ChromaDB
```env
CHROMA_PATH=./chroma_data
```

### LLM (OpenAI)
```env
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=2000
```

### Embeddings
```env
EMBEDDING_MODEL=text-embedding-3-small
```

### Document Processing
```env
CHUNK_SIZE=1000
CHUNK_OVERLAP=100
TOP_K_RESULTS=5
SIMILARITY_THRESHOLD=0.3
```

## 🗄️ Database

### PostgreSQL Setup

```bash
# Create database
createdb stock_bot

# Create user (if needed)
createuser stock_user
```

Then set in `.env`:
```env
DATABASE_URL=postgresql://stock_user:password@localhost:5432/stock_bot
```

### Initialize Database
```bash
python init_db.py
```

This creates three main tables:
- `stock_reports`: Report metadata and status
- `report_chunks`: Text chunks with metadata
- `user_queries`: Query history for analytics

## 📝 API Reference

### Handlers

**Command Handlers** (`command_handler.py`)
- `start()`: Welcome message and bot introduction
- `help_command()`: Help and usage guide
- `list_reports()`: List all available reports grouped by ticker
- `search()`: Search for reports by ticker

**Document Handler** (`document_handler.py`)
- `handle_document()`: Process uploaded PDF files
  - Validates file
  - Extracts metadata
  - Chunks text
  - Generates embeddings
  - Stores in database and ChromaDB

**Query Handler** (`query_handler.py`)
- `handle_query()`: Process user questions
  - Parses query for ticker and date
  - Searches ChromaDB with metadata filtering
  - Generates answer using LLM
  - Logs query and response

## 🔐 Important Rules

1. **Metadata Filtering**: All ChromaDB searches are filtered by ticker and date
2. **No Information Generation**: Answers only use content from uploaded reports
3. **Deduplication**: Reports with same ticker+date are replaced (not duplicated)
4. **Latest Report**: If no date specified, automatically use the latest available
5. **Unique Constraint**: Database enforces (ticker, report_date) uniqueness

## 📊 Report Processing Workflow

```
PDF Upload
    ↓
Validate file (size, format, structure)
    ↓
Extract text from PDF
    ↓
Extract metadata (ticker, date)
    ↓
Check for existing report
    ├→ If exists: Delete old embeddings & chunks
    ↓
Chunk text (with overlap)
    ↓
Generate embeddings
    ↓
Store chunks in PostgreSQL
    ↓
Store embeddings in ChromaDB with metadata
    ↓
Mark report as processed
    ↓
Send success response
```

## 🚨 Error Handling

The bot includes comprehensive error handling:
- File validation errors
- PDF parsing errors
- Database errors
- API errors (OpenAI, ChromaDB)
- Timeout handling

All errors are logged and user-friendly messages are sent.

## 📈 Logging

Logs are stored in `logs/bot.log` with rotation:
- File size limit: 10MB
- Backup files: 5
- Format: `timestamp - name - level - message`

Log levels can be set via `LOG_LEVEL` environment variable.

## 🧪 Testing

Run tests with:
```bash
pytest tests/
```

## 🐛 Debugging

Enable debug mode in `.env`:
```env
DEBUG=True
LOG_LEVEL=DEBUG
SQLALCHEMY_ECHO=true
```

## 🤝 Support

For issues or questions:
1. Check logs in `logs/bot.log`
2. Verify environment variables
3. Ensure database is running
4. Check OpenAI API status

## 📄 License

[Add your license here]

## 🙏 Acknowledgments

- Telegram Bot API
- OpenAI API
- ChromaDB
- SQLAlchemy
- python-telegram-bot

---

**Version**: 1.0.0
**Last Updated**: 2026-06-01
- Telegram Bot Token
- 2GB+ RAM
- Linux/Windows/macOS

## Installation

### 1. Clone Repository
```bash
git clone <repository-url>
cd stock-report-bot
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
```bash
cp .env.example .env
# Edit .env with your settings
```

### 5. Database Setup
```bash
python -m alembic upgrade head
```

### 6. Run Bot
```bash
python main.py
```

## Usage

### Commands
- `/start` - Start the bot
- `/help` - Show available commands
- `/upload` - Upload a new PDF report
- `/list_reports` - Show all uploaded reports
- `/search <query>` - Search reports
- `/ask <question>` - Ask a question about reports

### Example Workflow
1. Send `/start` to begin
2. Send `/upload` and attach PDF file
3. Send `/ask What is the analysis for VNM stock?`
4. Bot responds with information from uploaded reports

## Project Structure

```
stock-report-bot/
├── src/
│   ├── handlers/           # Telegram command handlers
│   ├── utils/              # Utility functions
│   └── models/             # Database models
├── config/                 # Configuration files
├── tests/                  # Unit tests
├── uploads/                # Uploaded PDF files
├── requirements.txt        # Python dependencies
├── .env.example            # Environment template
└── main.py                 # Entry point
```

## Configuration

Create `.env` file:
```env
# Telegram
TELEGRAM_TOKEN=your_bot_token_here
TELEGRAM_ADMIN_ID=your_user_id

# Database
DATABASE_URL=postgresql://user:password@localhost/stock_bot

# Application
DEBUG=True
MAX_FILE_SIZE=52428800  # 50MB
LOG_LEVEL=INFO
```

## Development

### Running Tests
```bash
pytest tests/
```

### Code Style
```bash
black src/
flake8 src/
```

### Docker Deployment
```bash
docker-compose up -d
```

## Architecture

### PDF Processing Pipeline
1. PDF Upload → Validation → Storage
2. Text Extraction → Preprocessing → Normalization
3. Indexing → Vector Embeddings (optional)
4. Database Storage

### Query Processing Pipeline
1. User Question → Analysis
2. Relevant Document Search
3. Content Retrieval
4. Response Generation

## Security

- Input validation and sanitization
- File type verification
- User authentication
- Rate limiting
- Secure API token storage
- Encrypted sensitive data

## Performance

- PDF Processing: < 30 seconds
- Query Response: < 5 seconds
- Supports 50+ concurrent users
- Optimized for 1000+ documents

## Troubleshooting

### Bot not responding
- Check `TELEGRAM_TOKEN` in `.env`
- Verify bot token is valid
- Check network connectivity

### PDF upload fails
- Verify file is valid PDF
- Check file size < 50MB
- Ensure storage directory has write permissions

### Slow responses
- Check database connection
- Verify sufficient system resources
- Review search indexing

## Contributing

1. Fork repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

MIT License - See LICENSE file

## Support

For issues and questions, please create an issue on GitHub or contact the development team.

## Roadmap

- [ ] Support for multiple file formats (DOCX, XLSX)
- [ ] Advanced NLP for better question matching
- [ ] Multi-language support
- [ ] Report comparison features
- [ ] Automated report scheduling
- [ ] Web dashboard for report management
- [ ] Email notifications
- [ ] Advanced analytics

---

**Last Updated**: June 2026
**Version**: 1.0.0
