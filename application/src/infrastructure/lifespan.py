from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield