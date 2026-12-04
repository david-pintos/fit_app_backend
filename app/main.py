from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.init_db import init
from app.security.routes import auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    lifespan function to initialize and clear API contents
        The code before "yield" statement will be run before API execution.
        The code after "yield" statement will be run on exit.
    """
    init()
    yield


app = FastAPI(lifespan=lifespan)

# Inlcude all API routers with endpoints
app.include_router(auth)
