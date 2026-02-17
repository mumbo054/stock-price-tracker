import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    df = stock.history(period="6mo")
    
    df["MA20"] = df["Close"].rolling(20).mean()
    return df


def plot_stock(df, symbol):
    plt.figure()
    plt.plot(df.index, df["Close"], label="Close Price")
    plt.plot(df.index, df["MA20"], label="20-Day MA")
    
    plt.title(f"{symbol} Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.show()


def main():
    symbol = input("Enter stock symbol (example RELIANCE.NS): ").upper()
    
    df = get_stock_data(symbol)

    if df.empty:
        print("Invalid symbol or no data found.")
        return

    latest_price = df["Close"].iloc[-1]
    print(f"Latest price of {symbol}: ₹{latest_price:.2f}")

    plot_stock(df, symbol)


if __name__ == "__main__":
    main()
