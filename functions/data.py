import pandas as pd
import yfinance as yf

def download_data(ticker:str) -> pd.DataFrame:
    """
    Download historical data.

    Args:
        ticker (str): Ticker name.
    """

    df = yf.download(
        tickers = ticker,
        multi_level_index = False,
        period='1y'
    ).reset_index()

    return df




