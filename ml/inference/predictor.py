import joblib
import os
import pandas as pd
from configs.settings import settings

class Predictor:
    def __init__(self):
        self.model = None
        self._load_model()

    def _load_model(self):
        if os.path.exists(settings.MODEL_PATH):
            self.model = joblib.load(settings.MODEL_PATH)
    
    def predict(self, days: int) -> list:
        if self.model is None:
             self._load_model()
             
        if self.model is None:
             raise Exception("Model not trained yet.")

        future = self.model.make_future_dataframe(periods=days, include_history=False)
        forecast = self.model.predict(future)
        
        result = []
        for _, row in forecast.iterrows():
            result.append({
                "date": row['ds'].strftime('%Y-%m-%d'),
                "predicted_price": float(row['yhat']),
                "lower_bound": float(row['yhat_lower']),
                "upper_bound": float(row['yhat_upper'])
            })
            
        return result
