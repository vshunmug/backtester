import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

class YahooDataLoader:
    def __init__(self, config):
        self.config = config

    def load(self):
        end = datetime.today()
        start = end - timedelta(days=self.config['lookback_days'])
        df = yf.Ticker(self.config['symbol']).history(
            interval=self.config['interval'],
            start=start,
            end=end,
            auto_adjust=True
        )
        df.index = pd.to_datetime(df.index)
        df = df.resample(self.config['resample']).agg({
            'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'
        }).dropna()
        df.columns = [col.lower() for col in df.columns]
        df['volume'] = df['volume'].fillna(0)
        return df
