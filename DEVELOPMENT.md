# Development and Architecture Guide

## Architecture Overview

### Layered Architecture

```
┌─────────────────────────────────────────┐
│     Telegram Bot Interface              │
│  (Commands, Documents, Messages)        │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│     Handler Layer                       │
│  (command_handler, document_handler)    │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│     Business Logic Layer                │
│  (PDF processing, Search, Validation)   │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│     Data Access Layer                   │
│  (Database Models, ORM)                 │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│     Storage & External Services         │
│  (PostgreSQL, File System, Redis)       │
└─────────────────────────────────────────┘
```

## Module Responsibilities

### `src/handlers/`
- **command_handler.py**: Handle `/start`, `/help`, `/list_reports`, `/search` commands
- **document_handler.py**: Process PDF uploads
- **query_handler.py**: Handle user questions
- **error_handler.py**: Global error handling

### `src/utils/`
- **pdf_processor.py**: PDF text extraction, metadata extraction, chunking
- **text_extractor.py**: Text cleaning, keyword extraction, sentence splitting
- **search_engine.py**: Full-text search, semantic search, answer extraction
- **validators.py**: Input validation and sanitization

### `src/models/`
- **database.py**: SQLAlchemy configuration, session management
- **report_model.py**: Report database model
- **user_model.py**: User and QueryLog database models

## Data Flow

### PDF Upload Flow
```
User sends PDF → document_handler
    ↓
Validate file (type, size)
    ↓
Download from Telegram
    ↓
Extract text with pdf_processor
    ↓
Store in database
    ↓
Create search index
    ↓
Send confirmation to user
```

### Query Processing Flow
```
User sends question → query_handler
    ↓
Validate query
    ↓
Search relevant reports (search_engine)
    ↓
Extract relevant content
    ↓
Generate answer from content only
    ↓
Send answer to user
```

## Configuration Hierarchy

1. `.env` file (highest priority) - local overrides
2. `config/settings.py` - application defaults
3. Environment variables
4. Hardcoded defaults (lowest priority)

## Development Workflow

### Adding a New Command

1. Create handler function in `src/handlers/command_handler.py`:
```python
async def new_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Implementation
    pass
```

2. Register in `src/bot.py`:
```python
application.add_handler(CommandHandler("new_command", command_handler.new_command))
```

3. Add test in `tests/test_handlers.py`

4. Update `/help` command documentation

### Adding a New Utility Function

1. Create function in appropriate `src/utils/*.py` file
2. Add docstring with type hints
3. Create tests in `tests/test_*.py`
4. Update `API_REFERENCE.md`

### Adding a Database Model

1. Create model class in `src/models/`
2. Inherit from `Base`
3. Define table and columns
4. Add `to_dict()` method
5. Run: `python -c "from src.models.database import init_db; init_db()"`

## Testing Strategy

### Unit Tests
```bash
pytest tests/
```

### Test Coverage
- Aim for >80% coverage
- Test all public functions
- Test error conditions
- Mock external dependencies

### Test Organization
```
tests/
├── test_pdf_processor.py      # PDF processing tests
├── test_search_engine.py      # Search functionality tests
├── test_handlers.py           # Handler tests
└── test_validators.py         # Validation tests
```

## Deployment Checklist

### Pre-Deployment
- [ ] Run all tests: `pytest`
- [ ] Check code style: `black .`, `flake8 .`
- [ ] Update version in README
- [ ] Create release notes
- [ ] Backup database

### Deployment Steps
1. Pull latest code
2. Update dependencies: `pip install -r requirements.txt`
3. Run migrations: `python -c "from src.models.database import init_db; init_db()"`
4. Restart bot: `systemctl restart stock-bot`
5. Monitor logs: `tail -f logs/bot.log`

### Post-Deployment
- [ ] Verify bot responds to commands
- [ ] Test PDF upload
- [ ] Monitor error logs
- [ ] Check database connections
- [ ] Verify Redis cache (if enabled)

## Performance Optimization

### Database
- Add indexes on frequently queried columns
- Use connection pooling
- Implement query caching

### Search
- Use FAISS for semantic search
- Implement Redis caching
- Batch process reports

### Memory Management
- Chunk large PDFs
- Clear processed temporary files
- Use generators for large datasets

## Monitoring & Debugging

### Enable Debug Mode
```bash
DEBUG=True python main.py
```

### Check Logs
```bash
# Real-time monitoring
tail -f logs/bot.log

# Search for errors
grep "ERROR" logs/bot.log

# Filter by module
grep "pdf_processor" logs/bot.log
```

### Database Debugging
```bash
# Connect to database
psql postgresql://user:password@localhost/stock_bot_db

# Check tables
\dt

# Query users
SELECT * FROM users;
```

## Common Issues & Solutions

### Issue: Bot doesn't receive messages
**Solution**: Check TELEGRAM_TOKEN, verify bot is running

### Issue: PDF processing is slow
**Solution**: Optimize chunk size, add caching, use FAISS

### Issue: Search returns no results
**Solution**: Check indexing, verify report content was extracted

### Issue: Database connection errors
**Solution**: Verify DATABASE_URL, check credentials, test connection

## Future Enhancements

### Phase 2
- [ ] Advanced NLP with LLM integration
- [ ] Multi-language support
- [ ] Web dashboard for analytics

### Phase 3
- [ ] Automated report ingestion
- [ ] Real-time notifications
- [ ] Report comparison feature

### Phase 4
- [ ] Mobile app integration
- [ ] REST API
- [ ] Advanced user roles

## Code Quality Standards

### Style Guide
- Follow PEP 8
- Use type hints
- Write docstrings for all functions
- Max line length: 100 characters

### Naming Conventions
- Functions: snake_case
- Classes: PascalCase
- Constants: UPPER_SNAKE_CASE
- Private: _leading_underscore

### Documentation
- Module docstrings
- Function docstrings with Args, Returns, Raises
- Complex logic comments
- README sections updated
