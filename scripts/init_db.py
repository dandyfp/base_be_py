#!/usr/bin/env python3
# \"\"\"
# Initialize database with tables and first superuser
# \"\"\"
from sqlalchemy import text
from app.db.session import engine
from app.db.base import Base
from app.core.config import settings
from app.db.session import SessionLocal
from app.crud.crud_user import user as crud_user
from app.schemas.user import UserCreate

def init_db():
    # \"\"\"Create all tables\"\"\"
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully!")

def create_superuser():
    # \"\"\"Create first superuser\"\"\"
    db = SessionLocal()
    try:
        # Check if superuser exists
        user = crud_user.get_by_email(
            db, email=settings.FIRST_SUPERUSER_EMAIL
        )
        if user:
            print(f"⚠️  Superuser already exists: {settings.FIRST_SUPERUSER_EMAIL}")
            return
        
        # Create superuser
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER_EMAIL,
            username="admin",
            password=settings.FIRST_SUPERUSER_PASSWORD,
            full_name="Admin User",
            is_active=True,
        )
        user = crud_user.create(db, obj_in=user_in)
        
        # Make superuser
        user.is_superuser = True
        db.commit()
        
        print(f"✅ Superuser created: {settings.FIRST_SUPERUSER_EMAIL}")
        print(f"   Password: {settings.FIRST_SUPERUSER_PASSWORD}")
        
    except Exception as e:
        print(f"❌ Error creating superuser: {e}")
    finally:
        db.close()

def check_connection():
    # \"\"\"Test database connection\"\"\"
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ Database connection successful!")
            
            # Show MySQL version
            version = conn.execute(text("SELECT VERSION()")).fetchone()
            print(f"📊 MySQL Version: {version[0]}")
            
            # Show current database
            db = conn.execute(text("SELECT DATABASE()")).fetchone()
            print(f"📁 Current Database: {db[0]}")
            
            return True
            
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def main():
    print("=" * 60)
    print("Database Initialization")
    print("=" * 60)
    
    if not check_connection():
        print("\\n⚠️  Please check your database configuration in .env file")
        return
    
    print("\\n" + "-" * 60)
    init_db()
    
    print("\\n" + "-" * 60)
    create_superuser()
    
    print("\\n" + "=" * 60)
    print("✅ Database initialization completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()