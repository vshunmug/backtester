import backtrader as bt

class FVG(bt.Indicator):
    lines = ('is_fvg',)
    def __init__(self):
        self.lines.is_fvg = self.data.low(0) > self.data.high(-2)
