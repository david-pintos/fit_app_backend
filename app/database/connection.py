from typing import Annotated

from fastapi import Depends
from sqlalchemy import URL
from sqlmodel import Session, create_engine

import app.database.models
from app.config import Settings, get_settings

# Get settings for database configuration parameters
settings: Settings = get_settings()

# Database connection URL - uses PostgreSQL database
connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.database_user,
    password=settings.database_pass.get_secret_value(),
    host=settings.database_host,
    port=settings.database_port,
    database=settings.database_db,
)

# Database connection engine
engine = create_engine(connection_url)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
