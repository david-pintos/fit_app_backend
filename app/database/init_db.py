from sqlmodel import Session, SQLModel, select

import app.database.models
from app.config import Settings, get_settings
from app.database.connection import engine
from app.users.models import User


def init():
    """
    Initialize database with default data if it doesn't exist.
    """

    # Create new database tables
    SQLModel.metadata.create_all(engine)
    settings: Settings = get_settings()

    with Session(engine) as session:
        # Create admin user if it does not exist
        admin = session.exec(select(User).where(User.username == "admin")).first()
        if admin is None:
            admin = User(
                username=settings.admin_username,
                fullname=settings.admin_fullname,
                hashed_password=settings.admin_hashed_password,
            )

            # Add admin user if it doesn't exist
            session.add(admin)
            session.commit()
