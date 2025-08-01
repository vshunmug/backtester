import backtrader as bt
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# Use only recent 180 days (730-day intraday limit)
end_date = datetime.today()
start_date = end_date - timedelta(days=180)

# ✅ Use Ticker().history() for 1h data
raw_df = yf.Ticker('AAPL').history(interval='1h', start=start_date, end=end_date)

# 🔒 Sanity check
if raw_df.empty:
    raise ValueError("Data download failed or returned empty. Check ticker or internet.")

# Ensure datetime index for resampling
raw_df.index = pd.to_datetime(raw_df.index)

# ✅ Resample to 4h candles
data_df = raw_df.resample('4h').agg({
    'Open': 'first',
    'High': 'max',
    'Low': 'min',
    'Close': 'last',
    'Volume': 'sum'
}).dropna()

# Normalize and fix columns
data_df.columns = [col.lower() for col in data_df.columns]
data_df['volume'] = data_df['volume'].fillna(0)

# Feed to Backtrader
data = bt.feeds.PandasData(dataname=data_df)

# FVG Strategy
class FVGStrategy(bt.Strategy):
    def __init__(self):
        self.fvg_count = 0
        self.entry_price = None

    def next(self):
        i = len(self)
        if i < 3:
            return

        if self.data.low[0] > self.data.high[-2]:
            self.fvg_count += 1
            print(f"{self.data.datetime.datetime(0)} | FVG #{self.fvg_count}")

            if self.fvg_count == 2 and not self.position:
                self.entry_price = self.data.close[0]
                self.buy()
                print(f"{self.data.datetime.datetime(0)} | BUY @ {self.entry_price:.2f}")

        if self.position:
            if self.data.close[0] >= self.entry_price + 5:
                self.sell()
                print(f"{self.data.datetime.datetime(0)} | SELL @ {self.data.close[0]:.2f}")

    def notify_order(self, order):
        if order.status == order.Completed:
            action = 'BUY' if order.isbuy() else 'SELL'
            print(f'{self.data.datetime.date(0)} | {action} EXECUTED @ {order.executed.price:.2f}')

# Backtest engine
cerebro = bt.Cerebro()
cerebro.addstrategy(FVGStrategy)
cerebro.adddata(data)
cerebro.broker.set_cash(10000)
cerebro.run()

print(f"Final Portfolio Value: {cerebro.broker.getvalue():.2f}")
cerebro.plot(style='candlestick', volume=False)
