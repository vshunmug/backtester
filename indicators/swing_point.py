# indicators/swing_point.py

import backtrader as bt

class SwingPoint(bt.Indicator):
    lines = ('hh', 'll')
    params = dict()

    def __init__(self):
        self.addminperiod(3)

    def next(self):
        if len(self.data) < 4:
            return

        # Detect Higher High
        if self.data.high[-1] > self.data.high[-2] and self.data.high[-1] > self.data.high[0]:
            self.lines.hh[0] = self.data.high[-1]
        else:
            self.lines.hh[0] = float('nan')

        # Detect Lower Low
        if self.data.low[-1] < self.data.low[-2] and self.data.low[-1] < self.data.low[0]:
            self.lines.ll[0] = self.data.low[-1]
        else:
            self.lines.ll[0] = float('nan')
