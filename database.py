

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d9ac4aef3cc84c9695f34d5e5471bed3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA5NzA4MzksInAiOnsicm9hIjp7Im5zIjpbIjc0ZmNhMGIwLTAwY2ItNDk1My1hMjgwLWY3NDkzMzBmYTY2OCJdfSwicnciOnsibnMiOlsiNzRmY2EwYjAtMDBjYi00OTUzLWEyODAtZjc0OTMzMGZhNjY4Il19fSwicmlkIjoiN2VjN2RlNzctMjZiMS00M2RiLTg1MjktMmEzMjY0NjY5ZDNmIn0.MSgJ-qPoedFLq2-Mo7KODHvtjNQkD25uvnF1Aeejud6e0chgq0gdT2jj0wo3qfpnpGk-uDW9NzUu33_TcDUJDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

