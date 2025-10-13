import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from base_agent import Agent

class ArbitrageAgent(Agent):
    def __init__(self):
        super().__init__("arbitrage_001")
        self.exchanges = {
            'binance': ccxt.binance(),
            'kraken': ccxt.kraken()
        }
        self.opps = []
    
    async def run(self, symbols=["BTC/USDT", "ETH/USDT"]):
        await self.broadcast("Starting arbitrage scan", "start")
        
        for symbol in symbols:
            prices = await self.get_prices(symbol)
            opps = self.find_opps(prices, symbol)
            
            if opps:
                self.opps.extend(opps)
                for opp in opps:
                    if opp['profit'] > 2:
                        await self.broadcast({"opp": opp}, "alert")
        
        return self.opps
    
    async def get_prices(self, symbol):
        prices = {}
        for name, ex in self.exchanges.items():
            try:
                t = await asyncio.to_thread(ex.fetch_ticker, symbol)
                prices[name] = {'bid': t['bid'], 'ask': t['ask']}
                print(f"[{self.id}] {name}: ${t['last']:.2f}")
            except:
                pass
        return prices
    
    def find_opps(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    profit = ((prices[sell_ex]['bid'] - prices[buy_ex]['ask']) 
                             / prices[buy_ex]['ask']) * 100
                    if profit > 0.5:
                        opps.append({
                            'symbol': symbol,
                            'buy': buy_ex,
                            'sell': sell_ex,
                            'profit': round(profit, 2)
                        })
        return opps
    
    async def receive(self, msg):
        await super().receive(msg)
        if msg['type'] == "share_data" and "subdomains" in msg['content']:
            print(f"[{self.id}] Got subdomains from bug hunter, analyzing...")
