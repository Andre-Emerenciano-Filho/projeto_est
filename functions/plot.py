import plotly.express as px
from plotly.graph_objects import Figure
from functions.data import download_data

def plot_history(ticker:str) -> Figure:

    df = download_data(ticker)

    fig = px.line(
        df,
        x = 'Date',
        y = 'Close'
    )

    return fig
