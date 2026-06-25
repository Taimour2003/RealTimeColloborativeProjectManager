from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost/dbname")

# Async engine banana
engine = create_async_engine(DATABASE_URL, echo=True)

# Session maker jo async sessions generate karega
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

# Base class jisse saare models inherit karein ge
class Base(DeclarativeBase):
    pass