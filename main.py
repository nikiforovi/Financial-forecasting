from fastapi import FastAPI
from app.routers import forecasting

app = FastAPI(
    title="Financial Forecasting Platform",
    description="Baseline ML service for forecasting financial time series",
    version="0.1.0"
)

app.include_router(forecasting.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Financial Forecasting Platform API"}

# To run the application locally:
# uvicorn main:app --reload
