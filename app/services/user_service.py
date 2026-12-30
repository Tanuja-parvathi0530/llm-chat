from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.security.hashing import hash_password


def create_user(db: Session, data: UserCreate) -> User:
    user = User(**data.model_dump(exclude={"password"}),
                password=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
