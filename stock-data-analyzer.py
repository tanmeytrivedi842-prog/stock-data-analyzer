import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def fetch_stock_data(symbol="AAPL", period="5d"):
    print(f"📥 Fetching data for {symbol}...")
    stock = yf.Ticker(symbol)
    df = stock.history(period=period)
    return df

def analyze_stock(df):
    print("\n📊 Last 5 Records:")
    print(df.tail())

    # Calculate daily returns
    df["Daily Return (%)"] = df["Close"].pct_change() * 100
    print("\n📈 Daily Returns:")
    print(df[["Close", "Daily Return (%)"]].tail())

def plot_stock(df, symbol):
    plt.figure()
    plt.plot(df["Close"])
    plt.title(f"{symbol} Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.show()

if __name__ == "__main__":
    symbol = input("Enter stock symbol (example: AAPL, TSLA, INFY.NS): ").upper()
    
    data = fetch_stock_data(symbol)

    if data.empty:
        print("❌ Invalid stock symbol or no data found.")
    else:
        analyze_stock(data)
        plot_stock(data, symbol)
