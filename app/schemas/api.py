from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class LoadDataRequest(BaseModel):
    symbol: str = "BTC-USD"
    interval: str = "1d"
    period: str = "2y"

class GenericResponse(BaseModel):
    message: str
    status: str = "success"

class TrainResponse(BaseModel):
    message: str
    metrics: Dict[str, float]

class ForecastResponse(BaseModel):
    symbol: str
    forecast: List[Dict[str, Any]]
