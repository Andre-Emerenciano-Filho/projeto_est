import plotly.express as px
from plotly.graph_objects import Figure
from functions.data import download_data

def plot_history(ticker:str) -> Figure:

    df = download_data(ticker)

    if df.empty or not {'Date', 'Close'}.issubset(df.columns):
        raise ValueError(
            f"Não foram encontrados dados para '{ticker}'. "
            "Confira o ticker e tente novamente. Para ações da B3, use, "
            "por exemplo, BBAS3 ou BBAS3.SA."
        )

    fig = px.line(
        df,
        x = 'Date',
        y = 'Close'
    )

    return fig
