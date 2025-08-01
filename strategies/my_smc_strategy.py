from backtest.indicators import SwingPoint, BreakOfStructure, FairValueGap
import backtrader as bt

class MySMCStrategy(bt.Strategy):
    params = dict(
        target_profit=5,
        stop_loss=2,
        max_bars_hold=10
    )

    def __init__(self):
        self.swing = SwingPoint()
        self.bos = BreakOfStructure(data=self.data, hh=self.swing.hh, ll=self.swing.ll)
        self.fvg = FairValueGap()

        self.entry_price = None
        self.entry_bar = 0
        self.trades = []

    def next(self):
        close = self.data.close[0]

        if not self.position:
            if self.bos[0] == 1 and self.fvg[0] == 1:
                self.buy()
                self.entry_price = close
                self.entry_bar = len(self)
                print(f"{self.data.datetime.datetime(0)} | BUY @ {close:.2f}")

            elif self.bos[0] == -1 and self.fvg[0] == -1:
                self.sell()
                self.entry_price = close
                self.entry_bar = len(self)
                print(f"{self.data.datetime.datetime(0)} | SELL @ {close:.2f}")

        if self.position:
            if (self.position.size > 0 and close >= self.entry_price + self.p.target_profit) or \
               (self.position.size < 0 and close <= self.entry_price - self.p.target_profit):
                self.close()
                print(f"{self.data.datetime.datetime(0)} | TP HIT @ {close:.2f}")
            elif (self.position.size > 0 and close <= self.entry_price - self.p.stop_loss) or \
                 (self.position.size < 0 and close >= self.entry_price + self.p.stop_loss):
                self.close()
                print(f"{self.data.datetime.datetime(0)} | SL HIT @ {close:.2f}")
            elif len(self) - self.entry_bar >= self.p.max_bars_hold:
                self.close()
                print(f"{self.data.datetime.datetime(0)} | TIME EXIT @ {close:.2f}")

    def notify_trade(self, trade):
        if trade.isclosed:
            print(f"Trade closed: PnL = {trade.pnl:.2f}")
            self.trades.append(trade.pnl)
