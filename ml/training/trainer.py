import yfinance as yf
import pandas as pd
import joblib
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
from configs.settings import settings
import os

class ModelTrainer:
    def load_data(self, symbol: str, period: str, interval: str) -> None:
        """Fetch historical data using yfinance and save to CSV."""
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period, interval=interval)
        if df.empty:
            raise ValueError(f"No data found for symbol {symbol}")
        
        # Reset index to make Date a column
        df = df.reset_index()
        # Ensure 'Date' column exists (yfinance returns DatetimeIndex usually)
        if 'Datetime' in df.columns:
             df = df.rename(columns={'Datetime': 'Date'})
             df['Date'] = df['Date'].dt.tz_localize(None) # Strip timezone for Prophet
        elif 'Date' in df.columns:
             df['Date'] = df['Date'].dt.tz_localize(None)

        # Ensure directory exists
        os.makedirs(os.path.dirname(settings.DATASET_PATH), exist_ok=True)
        # Save to csv
        df.to_csv(settings.DATASET_PATH, index=False)

    def train(self) -> dict:
        """Train a Prophet model on the saved dataset."""
        if not os.path.exists(settings.DATASET_PATH):
             raise FileNotFoundError("Dataset not found. Please load data first.")

        df = pd.read_csv(settings.DATASET_PATH)
        
        # Prophet expects 'ds' and 'y' columns
        prophet_df = pd.DataFrame()
        prophet_df['ds'] = pd.to_datetime(df['Date'])
        prophet_df['y'] = df['Close']
        
        # Simple train/test split (last 30 days as test)
        train_df = prophet_df.iloc[:-30]
        test_df = prophet_df.iloc[-30:]

        # Initialize and fit
        model = Prophet(yearly_seasonality=True, daily_seasonality=True)
        model.fit(train_df)

        # Evaluate
        predictions = model.predict(test_df[['ds']])
        mae = mean_absolute_error(test_df['y'], predictions['yhat'])
        rmse = np.sqrt(mean_squared_error(test_df['y'], predictions['yhat']))
        
        metrics = {
             "MAE": mae,
             "RMSE": rmse
        }

        # Fit on full data for production model
        final_model = Prophet(yearly_seasonality=True, daily_seasonality=True)
        final_model.fit(prophet_df)

        # Save model
        os.makedirs(os.path.dirname(settings.MODEL_PATH), exist_ok=True)
        joblib.dump(final_model, settings.MODEL_PATH)

        return metrics
