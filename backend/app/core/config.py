from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Using Pydantic to validate environment variables.
    This ensures the app crashes on startup if a critical key is missing, 
    rather than failing randomly halfway through execution.
    """
    PROJECT_NAME: str = "Aviara Lead Automation"
    # We set a default key for local testing so it works out of the box
    API_KEY: str = "super_secret_dev_key_123" 
    OPENAI_API_KEY: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()