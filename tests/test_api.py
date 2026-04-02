from fastapi.testclient import TestClient
from main import app
import os
import pytest

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Financial Forecasting Platform API"}

def test_compare_models():
    response = client.get("/models/compare")
    assert response.status_code == 200
    data = response.json()
    assert "models" in data
    assert "Prophet (Baseline)" in data["models"]
    
def test_forecast_without_model():
    # If the model hasn't been trained yet, it should return an error
    response = client.get("/forecast?symbol=BTC-USD&days=5")
    # In predictor.py, it raises Exception("Model not trained yet.") which FastAPI converts to 400
    assert response.status_code == 400
    assert "Model not trained yet" in response.json()["detail"] or "FileNotFoundError" in response.json()["detail"] or "Model not trained yet." in response.json()["detail"]

# More tests (like testing /assets/load and /train) would require mocking yfinance and Prophet, 
# which we can add later. For the baseline, we verify the endpoints are reachable.
