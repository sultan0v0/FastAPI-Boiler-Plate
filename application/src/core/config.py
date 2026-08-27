import logging
from pathlib import Path
from typing import Self

from pydantic import (
    Field,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict
from src.core.app import AppSubSettings


BASE_DIR = Path(__file__).resolve().parent.parent.parent

logger = logging.getLogger(__name__)


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=f"{BASE_DIR}/.env",
    )
    DATABASE_URL: str | None = Field(default=None)
    REDIS_URL: str | None = Field(default=None)
    MQ_URL: str | None = Field(default=None)
    app: AppSubSettings = AppSubSettings()

    @model_validator(mode="after")
    def check_model_config(self) -> Self:
        if self.REDIS_URL is None:
            logger.warning(msg="Redis URL wasn't given...")
        if self.DATABASE_URL is None:
            logger.warning(msg="Database URL wasn't given...")
        if self.MQ_URL is None:
            logger.warning(msg="Message Queue URL wasn't given...")
        return self

settings = AppSettings()
