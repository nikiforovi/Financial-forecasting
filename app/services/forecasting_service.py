from ml.training.trainer import ModelTrainer
from ml.inference.predictor import Predictor

class ForecastingService:
    def __init__(self):
        self.trainer = ModelTrainer()
        # Predictor is instantiated per request or single instance depending on use case.
        # For this baseline, we can instantiate it when needed to make sure it loads latest model.
        
    def load_data(self, symbol: str, interval: str, period: str) -> None:
        self.trainer.load_data(symbol=symbol, interval=interval, period=period)
        
    def train_model(self) -> dict:
        metrics = self.trainer.train()
        return metrics
        
    def get_forecast(self, symbol: str, days: int) -> list:
        # Re-instantiate predictor to ensure we load the latest model if it was just trained
        predictor = Predictor()
        forecast = predictor.predict(days)
        return forecast

    def compare_models(self) -> dict:
        # Placeholder for model comparison logic
        return {
             "models": ["Prophet (Baseline)"],
             "best_model": "Prophet",
             "status": "Comparison not fully implemented yet in baseline"
        }

forecasting_service = ForecastingService()
