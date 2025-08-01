import backtrader as bt
from backtest.dataLoader import YahooDataLoader
from backtest.strategies.fvg_strategy import ModularFVGStrategy
from backtest.strategies.my_smc_strategy import MySMCStrategy


def run_backtest(config):
    df = YahooDataLoader(config).load()
    data = bt.feeds.PandasData(dataname=df)

    cerebro = bt.Cerebro()
    cerebro.addstrategy(MySMCStrategy,
                        target_profit=config['target_profit'],
                        stop_loss=config['stop_loss'],
                        max_bars_hold=config['max_bars_hold'])

    cerebro.adddata(data)
    cerebro.broker.set_cash(10000)
    cerebro.run()
    cerebro.plot(style='candlestick', volume=False)
