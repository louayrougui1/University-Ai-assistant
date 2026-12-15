from app.database.base import Base
from app.database.connection import engine

# Import models so SQLAlchemy registers their tables.
from app.database.models import Student, Conversation, Message


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
