from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Database_URL = "sqlite:///employees.db"

engine = create_engine(Database_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
base = declarative_base()


