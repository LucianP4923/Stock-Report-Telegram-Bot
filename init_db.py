"""
Database initialization script
"""
import logging
import asyncio
from config.settings import DATABASE_URL
from src.models.database import init_db, engine
from src.models import Base

logger = logging.getLogger(__name__)


async def create_database():
    """Create database and tables"""
    try:
        logger.info(f"Creating database tables...")
        await init_db()
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
        raise


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(create_database())
