import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

class ForecastEngine:
    def __init__(self, df):
        self.df = df
        
    def predict_arima(self, steps=30):
        """
        Predict stock price using ARIMA.
        Returns predicted prices for next `steps` days.
        """
        if self.df is None or self.df.empty:
            return []

        try:
            # Use only Close price
            data = self.df['Close'].values
            # Fit model (simple order for demo)
            model = ARIMA(data, order=(5,1,0))
            model_fit = model.fit()
            
            # Forecast
            forecast = model_fit.forecast(steps=steps)
            return forecast.tolist()
        except Exception as e:
            print(f"ARIMA Error: {e}")
            return []

    def predict_linear_regression(self, steps=30):
        """
        Simple trend prediction using Linear Regression on timestamps.
        """
        if self.df is None or self.df.empty:
            return []

        try:
            df = self.df.reset_index()
            # Convert dates to ordinal
            df['Date_Ordinal'] = pd.to_datetime(df['Date']).map(pd.Timestamp.toordinal)
            
            X = df[['Date_Ordinal']]
            y = df['Close']
            
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
            
            model = LinearRegression()
            model.fit(X_train, y_train)
            
            # Predict next `steps` days
            last_date = df['Date_Ordinal'].iloc[-1]
            future_dates = np.array([last_date + i for i in range(1, steps + 1)]).reshape(-1, 1)
            
            predictions = model.predict(future_dates)
            return predictions.tolist()
        except Exception as e:
            print(f"Regression Error: {e}")
            return []

    def get_ensemble_prediction(self, steps=30):
        """Average of models."""
        arima_pred = self.predict_arima(steps)
        lr_pred = self.predict_linear_regression(steps)
        
        if arima_pred and lr_pred:
            return [(a + l) / 2 for a, l in zip(arima_pred, lr_pred)]
        elif arima_pred:
            return arima_pred
        elif lr_pred:
            return lr_pred
        else:
            return []
