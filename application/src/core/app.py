from pydantic import BaseModel, Field


class AppSubSettings(BaseModel):
    PROJECT_NAME: str = "{{ cookiecutter.project_name }}"
    VERSION: str = "0.0.1"
    description: str | None = Field(default=None)
    debug: bool = Field(default=False)
    cors_origins: list[str] = [
        "localhost",
        "localhost:8080",
        "http://localhost:3000",
        "http://0.0.0.0:3000",
    ]
    roles: list[str] = [
        "admin",
        "user",
        "teacher",
    ]


