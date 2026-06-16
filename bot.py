import ccxt
import time
import pandas as pd

# ربط الحساب بالمفاتيح والباسورد الصحيح 100%
exchange = ccxt.okx({
    'apiKey': '8c2ef557-e827-4438-aab8-7a25d6d93b06',
    'secret': '56AC153F694B3AA47F6F1F9EF73E43D3',
    'password': '@Abu@shams@111223#',
    'enableRateLimit': True,
})

symbol = 'BTC/USDT'
amount = 0.0001

def calculate_rsi(symbol, timeframe='1m', period=14):
    try:
        bars = exchange.fetch_ohlcv(symbol, timeframe, limit=100)
        df = pd.DataFrame(bars, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi.iloc[-1]
    except:
        return None

print("🚀 Bot started successfully on cloud server!")

while True:
    try:
        ticker = exchange.fetch_ticker(symbol)
        current_price = ticker['last']
        rsi = calculate_rsi(symbol)
        
        if rsi is None:
            time.sleep(10)
            continue
            
        print(f"Price: {current_price}$ | RSI: {rsi:.2f}")
        
        balance = exchange.fetch_balance()
        usdt_balance = balance['free'].get('USDT', 0)
        btc_balance = balance['free'].get('BTC', 0)
        
        if rsi < 30 and usdt_balance > 6.5:
            order = exchange.create_order(symbol, 'market', 'buy', amount)
            print(f"🟢 Bought at: {current_price}")
            
        elif rsi > 70 and btc_balance >= amount:
            order = exchange.create_order(symbol, 'market', 'sell', amount)
            print(f"🔴 Sold at: {current_price}")
            
    except Exception as e:
        print(f"Error: {e}")
        
    time.sleep(30)