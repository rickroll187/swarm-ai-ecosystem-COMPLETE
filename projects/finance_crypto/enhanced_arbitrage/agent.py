import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class EnhancedArbitrageAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "EnhancedArbitrage")
        
        # Initialize exchanges
        self.exchanges = {
            'kraken': ccxt.kraken({
                'apiKey': self.get_env('KRAKEN_API_KEY'),
                'secret': self.get_env('KRAKEN_SECRET')
            }),
            'binance': ccxt.binance(),
            'coinbase': ccxt.coinbase(),
            'bybit': ccxt.bybit(),  # Added for enhanced coverage
            'kucoin': ccxt.kucoin()  # Added for enhanced coverage
        }
        
        # ALL ISO 20022 COMPLIANT COINS
        self.iso_coins = [
            'XRP/USDT',   # Ripple
            'XLM/USDT',   # Stellar
            'ALGO/USDT',  # Algorand
            'HBAR/USDT',  # Hedera
            'IOTA/USDT',  # IOTA
            'XDC/USDT',   # XDC Network
            'CSPR/USDT',  # Casper
            'QNT/USDT',   # Quant
        ]
        
        # REAL WORLD ASSET (RWA) TOKENS
        self.rwa_coins = [
            'ONDO/USDT',  # Ondo Finance
            'RIO/USDT',   # Realio
            'PROPS/USDT', # Props
            'TRU/USDT',   # TrueFi
            'MPL/USDT',   # Maple Finance
            'CFG/USDT',   # Centrifuge
        ]
        
        # MAJOR CRYPTOS
        self.major_coins = [
            'BTC/USDT',
            'ETH/USDT',
            'BNB/USDT',
            'SOL/USDT',
            'ADA/USDT',
            'AVAX/USDT',
            'DOT/USDT',
            'MATIC/USDT',
            'LINK/USDT',
            'UNI/USDT',
        ]
        
        # COMBINE ALL
        self.all_coins = self.major_coins + self.iso_coins + self.rwa_coins
        
        self.opportunities = []
    
    async def update_coins_dynamically(self):  # Added for dynamic enhancement
        import requests
        try:
            response = requests.get("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=50")
            data = response.json()
            new_coins = [f"{coin['symbol'].upper()}/USDT" for coin in data if coin['market_cap'] > 100000000]
            self.all_coins = list(set(self.all_coins + new_coins[:10]))  # Add top 10 new
            logging.info(f"Added {len(new_coins[:10])} new coins dynamically!")
            print(f"Added {len(new_coins[:10])} new coins dynamically!")
        except Exception as e:
            logging.error(f"Dynamic coin update error: {str(e)}")
            print(f"Dynamic coin update error: {str(e)}")
    
    async def run(self):
        await self.update_coins_dynamically()  # Added call for dynamic update
        await self.broadcast(f"Enhanced Arbitrage: Monitoring {len(self.all_coins)} coins!", "start")
        
        print(f"[{self.type}] 🌐 ISO 20022 Coins: {len(self.iso_coins)}")
        print(f"[{self.type}] 🏛️  RWA Tokens: {len(self.rwa_coins)}")
        print(f"[{self.type}] 💎 Major Cryptos: {len(self.major_coins)}")
        print(f"[{self.type}] 📊 TOTAL MONITORING: {len(self.all_coins)} pairs")
        print()
        
        # Check top opportunities
        for symbol in self.all_coins[:15]:  # Start with first 15
            try:
                prices = await self.get_prices(symbol)
                
                if prices:
                    opps = self.find_opportunities(prices, symbol)
                    if opps:
                        self.opportunities.extend(opps)
                        
                        # Share with ecosystem
                        await self.broadcast({
                            "symbol": symbol,
                            "opportunities": opps
                        }, "alert")
                
                # Small delay to avoid rate limits
                await asyncio.sleep(0.5)
            
            except Exception as e:
                print(f"[{self.type}] {symbol} error: {str(e)[:50]}")
        
        # Summary
        if self.opportunities:
            print(f"\n[{self.type}] 🚨 FOUND {len(self.opportunities)} OPPORTUNITIES!")
            for opp in self.opportunities[:5]:
                print(f"  💰 {opp['symbol']}: {opp['profit']}% profit")
        
        self.record_attempt(len(self.opportunities) > 0)
        
        return self.opportunities
    
    async def get_prices(self, symbol):
        prices = {}
        
        for name, ex in self.exchanges.items():
            try:
                ticker = await asyncio.to_thread(ex.fetch_ticker, symbol)
                prices[name] = {
                    'bid': ticker.get('bid', 0),
                    'ask': ticker.get('ask', 0),
                    'last': ticker.get('last', 0)
                }
            except:
                pass  # Skip if pair not available on exchange
        
        return prices
    
    def find_opportunities(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    buy_ask = prices[buy_ex]['ask']
                    sell_bid = prices[sell_ex]['bid']
                    
                    if buy_ask > 0 and sell_bid > 0:
                        profit = ((sell_bid - buy_ask) / buy_ask) * 100
                        
                        if profit > 0.3:  # 0.3% threshold
                            opps.append({
                                'symbol': symbol,
                                'buy': buy_ex,
                                'sell': sell_ex,
                                'buy_price': buy_ask,
                                'sell_price': sell_bid,
                                'profit': round(profit, 2)
                            })
        
        # Added Ollama integration for analysis
        import ollama
        def query_ollama(prompt, model='phi3-mini-amd'):
            try:
                response = ollama.generate(model=model, prompt=prompt)
                return response['response']
            except:
                return "Ollama error"
        analysis = query_ollama(f"Analyze arbitrage opportunities: {json.dumps(opps)}")
        print(f"Ollama Analysis: {analysis}")
        logging.info(f"Ollama Analysis: {analysis}")
        
        return opps
