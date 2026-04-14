"""Database configuration and connection for BJJ Knowledge Graph Backend"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.ext.declarative import declarative_base
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Database URL - SQLite for development (change to PostgreSQL for production)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bjj_knowledge_graph.db")

# Create engine with appropriate settings for the database type
if ".db" in DATABASE_URL:
    # SQLite
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}  # Required for SQLite
    )
else:
    # PostgreSQL (or other SQL)
    engine = create_engine(DATABASE_URL, pool_recycle=3600)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for declarative models
Base = declarative_base()


def init_db():
    """Initialize/create database tables"""
    try:
        Base.metadata.create_all(bind=engine)
        print("Database tables created/initialized successfully")
    except Exception as e:
        print(f"Database initialization error: {e}")


def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
