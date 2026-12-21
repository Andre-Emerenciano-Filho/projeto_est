import streamlit as st
from functions.plot import plot_history

ticker = st.sidebar.text_input(
   'Ticker:', value = 'AAPL'
)

st.title(f'Stock price from {ticker}')

fig = plot_history(ticker)
st.plotly_chart(fig)

