from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


SQLALCHEMY_DATABASE_URL = "sqlite:///./calendar_dev.db"

# Using the default check_same_thread=False because we're (mis)using sync SQLAlchemy in async routes.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    Dependency that yields a database session.

    NOTE: This is a synchronous session being used from async routes.
    That will generate warnings under load and isn't ideal.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


