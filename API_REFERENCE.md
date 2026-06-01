# API Reference

## Command Handlers

### `/start`
**Description**: Initialize bot with user
**Usage**: `/start`
**Response**: Welcome message with available features

### `/help`
**Description**: Show help information
**Usage**: `/help`
**Response**: List of commands and usage examples

### `/list_reports`
**Description**: Display all uploaded reports
**Usage**: `/list_reports`
**Response**: List of reports with metadata

### `/search <query>`
**Description**: Search in uploaded reports
**Usage**: `/search VNM stock analysis`
**Response**: Relevant report sections matching the query

## Message Handlers

### PDF Document Upload
**Description**: Upload PDF stock analysis reports
**Usage**: Send PDF file directly to bot
**Response**: Confirmation with processing status

### Text Query
**Description**: Ask questions about uploaded reports
**Usage**: Send any text message (not a command)
**Response**: Answer based on report content

## Response Formats

### Success Response
```json
{
  "status": "success",
  "message": "Operation completed successfully",
  "data": {}
}
```

### Error Response
```json
{
  "status": "error",
  "message": "Error description",
  "code": "ERROR_CODE"
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| `FILE_TOO_LARGE` | Uploaded file exceeds size limit |
| `INVALID_FILE_TYPE` | File is not PDF format |
| `PROCESSING_ERROR` | Error during PDF processing |
| `NO_RESULTS` | No relevant information found |
| `DATABASE_ERROR` | Database connection error |
| `INVALID_QUERY` | Query validation failed |

## Data Models

### Report
```python
{
    "id": int,
    "file_name": str,
    "user_id": int,
    "upload_date": datetime,
    "is_processed": bool,
    "stock_symbols": List[str],
    "pages": int
}
```

### User
```python
{
    "id": int,
    "telegram_id": int,
    "username": str,
    "first_name": str,
    "is_active": bool,
    "created_at": datetime
}
```

### QueryLog
```python
{
    "id": int,
    "user_id": int,
    "query": str,
    "response": str,
    "report_ids": List[int],
    "timestamp": datetime
}
```

## Database Schema

### reports Table
```sql
CREATE TABLE reports (
    id INTEGER PRIMARY KEY,
    file_name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    user_id INTEGER NOT NULL,
    content TEXT,
    extracted_text TEXT,
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_size INTEGER,
    pages INTEGER,
    is_processed BOOLEAN DEFAULT FALSE,
    processing_date DATETIME,
    stock_symbols VARCHAR(500),
    is_indexed BOOLEAN DEFAULT FALSE,
    embedding_vector TEXT,
    title VARCHAR(255),
    author VARCHAR(255),
    subject VARCHAR(500)
);
```

### users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    telegram_id INTEGER UNIQUE NOT NULL,
    username VARCHAR(255),
    first_name VARCHAR(255),
    last_name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    is_admin BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_queries INTEGER DEFAULT 0,
    total_uploads INTEGER DEFAULT 0
);
```

### query_logs Table
```sql
CREATE TABLE query_logs (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    telegram_id INTEGER NOT NULL,
    query TEXT NOT NULL,
    response TEXT,
    report_ids VARCHAR(500),
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Utility Functions

### PDF Processing
```python
# Extract text from PDF
from src.utils.pdf_processor import extract_text_from_pdf
text = extract_text_from_pdf("path/to/report.pdf")

# Chunk text
from src.utils.pdf_processor import chunk_text
chunks = chunk_text(text, chunk_size=500, overlap=50)

# Extract metadata
from src.utils.pdf_processor import extract_metadata_from_pdf
metadata = extract_metadata_from_pdf("path/to/report.pdf")
```

### Text Processing
```python
# Extract keywords
from src.utils.text_extractor import extract_keywords
keywords = extract_keywords(text, num_keywords=10)

# Find stock symbols
from src.utils.text_extractor import find_stock_symbols
symbols = find_stock_symbols(text)

# Clean text
from src.utils.text_extractor import clean_text
cleaned = clean_text(text)
```

### Search
```python
# Simple search
from src.utils.search_engine import SimpleSearchEngine
engine = SimpleSearchEngine()
engine.add_document("doc1", content, metadata)
results = engine.search("query", top_k=5)

# Extract answer
from src.utils.search_engine import extract_answer_from_content
answer = extract_answer_from_content("question", content)
```

### Validation
```python
# Validate PDF
from src.utils.validators import validate_pdf_file
is_valid = validate_pdf_file("path/to/file.pdf")

# Validate query
from src.utils.validators import validate_query
is_valid = validate_query(user_query)

# Sanitize query
from src.utils.validators import sanitize_query
clean_query = sanitize_query(user_input)
```

## Configuration Variables

See [config/settings.py](config/settings.py) for all available configuration options.

Key variables:
- `TELEGRAM_TOKEN` - Telegram bot token
- `DATABASE_URL` - Database connection string
- `UPLOAD_DIR` - PDF upload directory
- `MAX_FILE_SIZE` - Maximum file size (bytes)
- `SEARCH_TOP_K` - Number of search results
- `LOG_LEVEL` - Logging level (DEBUG, INFO, WARNING, ERROR)

## Rate Limiting

Configured per:
- User: 100 requests per hour (default)
- File upload: 1 file per 10 seconds
- Query: 1 query per second

Configure in `.env`:
```env
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=3600
```

## Logging

Logs are written to:
- Console (stdout)
- File: `logs/bot.log`

Log format:
```
2024-01-15 10:30:45,123 - module_name - INFO - Message text
```

Access logs:
```bash
# Watch live logs
tail -f logs/bot.log

# Search logs
grep "ERROR" logs/bot.log

# Use test mode
DEBUG=True python main.py
```
