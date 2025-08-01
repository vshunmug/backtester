# indicators/fair_value_gap.py

import backtrader as bt

class FairValueGap(bt.Indicator):
    lines = ('fvg',)

    def __init__(self):
        self.addminperiod(3)

    def next(self):
        # Bullish FVG
        if self.data.low[0] > self.data.high[-2]:
            self.lines.fvg[0] = 1
        # Bearish FVG
        elif self.data.high[0] < self.data.low[-2]:
            self.lines.fvg[0] = -1
        else:
            self.lines.fvg[0] = 0
