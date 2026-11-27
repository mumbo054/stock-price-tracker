# Stock Price Tracker

A lightweight Python script that fetches 6-month historical stock data using `yfinance`, calculates the 20-day moving average (`MA20`), prints the latest closing price, and plots the price trend with `matplotlib`.

## Features

- Fetches 6 months (`6mo`) of historical stock data from Yahoo Finance
- Displays the latest closing price in the terminal
- Calculates and overlays a **20-day Moving Average (20-Day MA)** on top of the closing price
- Supports NSE tickers (e.g., `RELIANCE.NS`, `TCS.NS`) as well as other Yahoo Finance symbols

## Prerequisites

- Python 3.8+
- Dependencies:
  - `yfinance`
  - `pandas`
  - `matplotlib`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mumbo054/stock-price-tracker.git
   cd stock-price-tracker
   ```

2. Install the required packages:
   ```bash
   pip install yfinance pandas matplotlib
   ```

## Usage

Run the script:
```bash
python stock_tracker.py
```

When prompted, enter a stock ticker symbol:
```text
Enter stock symbol (example RELIANCE.NS): RELIANCE.NS
```

The script will print the latest closing price (formatted in `₹`) in the terminal and open a `matplotlib` chart showing the closing price and 20-day moving average over the past 6 months.

## Project Structure

```text
stock-price-tracker/
├── stock_tracker.py    # Main script to fetch data, compute MA20, and plot trends
├── requirements.txt    # Dependencies file
└── README.md           # Project documentation
```
