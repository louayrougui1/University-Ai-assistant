import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app.cli.theme import ERROR_STYLE, style

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    print(style("Database error: DATABASE_URL is not configured.", *ERROR_STYLE))
    raise SystemExit(1)

try:
    engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True)

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

except Exception as error:
    print(style(f"\nDatabase connection failed: {error}", *ERROR_STYLE))
    raise SystemExit(1)

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
