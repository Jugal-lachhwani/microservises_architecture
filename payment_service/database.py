"""🔐 database.py — Line-by-Line
from sqlalchemy import create_engine
Imports the function that creates a connection to your database.
Think of this as: “how Python talks to the DB.”
from sqlalchemy.orm import sessionmaker, declarative_base
sessionmaker → creates a Session factory
A session = a temporary workspace to interact with DB (query, insert, update)
declarative_base → base class used to define tables as Python classes
DATABASE_URL = "sqlite:///./users.db"
This is the connection string
"sqlite:///./users.db" means:
Use SQLite
Store DB file in current directory as users.db

👉 If using PostgreSQL, this would look like:

postgresql://user:password@localhost/dbname
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
Creates the actual DB engine (connection handler)
Important part:
check_same_thread=False
SQLite normally restricts access to a single thread
FastAPI runs multiple threads → this disables that restriction
SessionLocal = sessionmaker(bind=engine)
Creates a Session factory
Every time you call SessionLocal(), you get a new DB session

👉 Think:

engine = connection
SessionLocal() = “open a tab to work with DB”
Base = declarative_base()
This is the base class for all your models
Every table class will inherit from this

👉 Without this, SQLAlchemy doesn't know what is a table."""



from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

password = os.getenv("postgres_password")

DATABASE_URL = f"postgresql://postgres:{password}@localhost/auth_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()