import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


def _default_sqlite_url() -> str:
    """Fallback local/demo database.

    On Vercel, use DATABASE_URL with an external PostgreSQL database for persistence.
    The /tmp fallback only avoids a hard crash when the environment variable is missing.
    """
    if os.getenv("VERCEL"):
        return "sqlite:////tmp/chamados_demo.db"

    db_path = Path(__file__).resolve().parents[1] / "chamados_local.db"
    return f"sqlite:///{db_path}"


DATABASE_URL = os.getenv("DATABASE_URL", _default_sqlite_url())

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args=connect_args,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
