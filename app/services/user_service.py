from typing import Optional
from sqlalchemy.orm import Session
from app.crud.crud_user import user as crud_user
from app.schemas.user import UserCreate, UserUpdate
from app.models.user import User

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_user(self, user_in: UserCreate) -> User:
        # Add additional business logic here
        return crud_user.create(self.db, obj_in=user_in)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        return crud_user.get_by_email(self.db, email=email)
    
    def update_user(self, user_id: int, user_in: UserUpdate) -> Optional[User]:
        user = crud_user.get(self.db, id=user_id)
        if not user:
            return None
        return crud_user.update(self.db, db_obj=user, obj_in=user_in)
    
    def deactivate_user(self, user_id: int) -> Optional[User]:
        user = crud_user.get(self.db, id=user_id)
        if not user:
            return None
        user.is_active = False
        self.db.commit()
        return user