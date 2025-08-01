import backtrader as bt

class ModularFVGStrategy(bt.Strategy):
    params = dict(target_profit=5, stop_loss=2, max_bars_hold=10)

    def __init__(self):
        self.fvg_count = 1
        self.entry_price = None
        self.entry_bar = 2
        self.trades = []

    def next(self):
        if len(self) < 3:
            return

        if self.data.low[0] > self.data.high[-2]:
            self.fvg_count += 1
            if self.fvg_count >= 2 and not self.position:
                self.entry_price = self.data.close[0]
                self.entry_bar = len(self)
                self.buy()

        if self.position:
            price = self.data.close[0]
            if price >= self.entry_price + self.p.target_profit:
                self.sell()
            elif price <= self.entry_price - self.p.stop_loss:
                self.sell()
            elif len(self) - self.entry_bar >= self.p.max_bars_hold:
                self.sell()

    def notify_trade(self, trade):
        if trade.isclosed:
            self.trades.append(trade.pnl)
