from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
from app.core.config import settings

# MySQL Engine dengan connection pooling optimized
engine = create_engine(
    settings.DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,                    # Jumlah koneksi persistent
    max_overflow=20,                 # Jumlah koneksi extra
    pool_pre_ping=True,              # Test connection sebelum use
    pool_recycle=3600,               # Recycle connection setiap 1 jam
    echo=False,                      # Set True untuk debug SQL
    connect_args={
        "charset": "utf8mb4",
        "connect_timeout": 30,
    }
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()