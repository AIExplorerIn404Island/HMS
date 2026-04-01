"""
Database configuration and initialization for HMS
"""
import os
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.base import Base

# Database URL - SQLite for development
DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///hms.db')

# Create engine
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    connect_args={'check_same_thread': False}  # SQLite specific
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Database instance
db = Base.metadata

def init_db():
    """
    Initialize the database by creating all tables.
    Call this function once at application startup.
    """
    print("Initializing database...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")


def get_db():
    """
    Dependency injection helper for getting database sessions.
    Returns a new database session.
    """
    db_session = SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()


def get_session() -> Session:
    """
    Get a database session.
    Returns a new session that should be closed after use.
    """
    return SessionLocal()
