import pandas as pd
import yfinance as yf
import re


def normalize_ticker(ticker: str) -> str:
    """Normalize ticker input and add Yahoo Finance's B3 suffix when omitted."""
    ticker = ticker.strip().upper()
    if re.fullmatch(r"[A-Z]{4}\d{1,2}", ticker):
        return f"{ticker}.SA"
    return ticker

def download_data(ticker:str) -> pd.DataFrame:
    """
    Download historical data.

    Args:
        ticker (str): Ticker name.
    """

    ticker = normalize_ticker(ticker)
    df = yf.download(
        tickers = ticker,
        multi_level_index = False,
        period='1y',
        progress=False,
    ).reset_index()

    return df




