from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

db_url = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/producydb"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()