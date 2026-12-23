import streamlit as st
from functions.plot import plot_history

ticker = st.sidebar.text_input(
   'Ticker:', value = 'AAPL'
)

st.title(f'Stock price from {ticker}')

if ticker.strip():
    try:
        fig = plot_history(ticker)
        st.plotly_chart(fig)
    except ValueError as error:
        st.error(str(error))
else:
    st.info('Digite o ticker de uma ação para consultar o histórico.')

