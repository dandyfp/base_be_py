#!/usr/bin/env python3
# \"\"\"
# Create a superuser interactively
# \"\"\"
import getpass
from app.db.session import SessionLocal
from app.crud.crud_user import user as crud_user
from app.schemas.user import UserCreate

def create_superuser():
    db = SessionLocal()
    try:
        print("Create Superuser")
        print("-" * 40)
        
        email = input("Email: ").strip()
        username = input("Username: ").strip()
        full_name = input("Full Name: ").strip()
        password = getpass.getpass("Password: ")
        password_confirm = getpass.getpass("Confirm Password: ")
        
        if password != password_confirm:
            print("❌ Passwords do not match!")
            return
        
        # Check if user exists
        if crud_user.get_by_email(db, email=email):
            print(f"❌ User with email {email} already exists!")
            return
        
        if crud_user.get_by_username(db, username=username):
            print(f"❌ User with username {username} already exists!")
            return
        
        # Create user
        user_in = UserCreate(
            email=email,
            username=username,
            password=password,
            full_name=full_name,
            is_active=True
        )
        
        user = crud_user.create(db, obj_in=user_in)
        user.is_superuser = True
        db.commit()
        
        print(f"\\n✅ Superuser created successfully!")
        print(f"   Email: {email}")
        print(f"   Username: {username}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_superuser()