import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL_PATH: str = os.path.join("data", "prophet_model.pkl")
    DATASET_PATH: str = os.path.join("data", "historical_data.csv")
    DEVICE: str = "cpu"
    FORECAST_HORIZON: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
