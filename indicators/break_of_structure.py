# indicators/break_of_structure.py

import backtrader as bt
import math

class BreakOfStructure(bt.Indicator):
    lines = ('bos',)
    params = (('direction', 'both'), ('hh', None), ('ll', None))  # Proper Backtrader params tuple

    minperiod = 4

    def next(self):
        # Ensure enough bars for all negative indices used below
        if len(self.data) < 1:
            return
        try:
            hh = self.p.hh[-1] if self.p.hh is not None else float('nan')
        except IndexError:
            hh = float('nan')
        try:
            ll = self.p.ll[-1] if self.p.ll is not None else float('nan')
        except IndexError:
            ll = float('nan')
        close = self.data.close[0]

        # Bullish BOS: close > recent swing high
        if self.p.direction in ['bullish', 'both']:
            if not math.isnan(hh) and close > hh:
                self.lines.bos[0] = 1
                return

        # Bearish BOS: close < recent swing low
        if self.p.direction in ['bearish', 'both']:
            if not math.isnan(ll) and close < ll:
                self.lines.bos[0] = -1
                return

        self.lines.bos[0] = 0
