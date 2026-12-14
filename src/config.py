from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Production Streaming LLM API"
    ENVIRONMENT: str ="development"
    API_KEY: str
    LLM_MODEL:str
    RATE_LIMIT:int = 10
    RATE_LIMIT_WINDOW:int = 60
    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
    

settings = Settings()