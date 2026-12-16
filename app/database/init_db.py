from app.database.base import Base
from app.database.connection import engine
from app.cli.theme import SUCCESS_STYLE, style

# Import models so SQLAlchemy registers their tables.
from app.database.models import Student, Conversation, Message


def create_tables():
    Base.metadata.create_all(bind=engine)
    print(style("Database tables created successfully!", *SUCCESS_STYLE))


if __name__ == "__main__":
    create_tables()
