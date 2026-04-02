from fastapi import APIRouter, HTTPException
from app.schemas.api import LoadDataRequest, GenericResponse, TrainResponse, ForecastResponse
from app.services.forecasting_service import forecasting_service

router = APIRouter(tags=["forecasting"])

@router.post("/assets/load", response_model=GenericResponse)
def load_assets(request: LoadDataRequest):
    try:
        forecasting_service.load_data(request.symbol, request.interval, request.period)
        return {"message": f"Successfully loaded data for {request.symbol}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/train", response_model=TrainResponse)
def train():
    try:
        metrics = forecasting_service.train_model()
        return {"message": "Model trained successfully", "metrics": metrics}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/models/compare")
def compare_models():
    """Returns a mocked comparison for the baseline."""
    return forecasting_service.compare_models()

@router.get("/forecast", response_model=ForecastResponse)
def forecast(symbol: str = "BTC-USD", days: int = 30):
    try:
        predictions = forecasting_service.get_forecast(symbol, days)
        return {"symbol": symbol, "forecast": predictions}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
