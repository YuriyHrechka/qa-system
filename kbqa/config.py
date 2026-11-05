from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="KBQA_",
        env_file=".env",
        env_file_encoding="utf-8",
        frozen=True,
    )

    log_level: LogLevel = "INFO"
