import streamlit as st
import pandas as pd
import yfinance as yf
import datetime
import plotly.graph_objects as go
import ta
from pages.utils.plotly_figure import plotly_table ,close_chart, candlestick, RSI, Moving_average, MACD

# setting page configuration
st.set_page_config(
    page_title="Stock Analysis",
    page_icon=":bar_chart:",
    layout="wide"
)

st.title("Stock Analysis")

col1, col2 ,col3= st.columns([1, 1,1])

today = datetime.date.today()

with col1:
    ticker = st.text_input("stock ticker", "TSLA")
with col2:
    start_date = st.date_input("choose Start date", datetime.date(today.year - 1, today.month, today.day))
with col3:
    end_date = st.date_input("choose End date", datetime.date(today.year, today.month, today.day))

st.subheader(ticker)

stock = yf.Ticker(ticker)

st.write(stock.info['longBusinessSummary'])
st.write("**Sector:**",stock.info['sector'])
st.write("**Full Time Employees:**",stock.info['fullTimeEmployees'])
st.write("**Website:**",stock.info['website'])

col1, col2 = st.columns([1, 1])

with col1:
    df = pd.DataFrame(index = ['Market cap','Beta','EPS','PE ratio'])
    df[''] = [stock.info['marketCap'], stock.info['beta'], stock.info['trailingEps'], stock.info['trailingPE']]
    fig_df = plotly_table(df)
    st.plotly_chart(fig_df,use_container_width=True)
with col2:
    df = pd.DataFrame(index = ['Qucik ratio','Revenue per share','Profit margin','Return on equity','Debt to equity'])
    df[''] = [stock.info['quickRatio'], stock.info['revenuePerShare'], stock.info['profitMargins'], stock.info['returnOnEquity'], stock.info['debtToEquity']]
    fig_df = plotly_table(df)
    st.plotly_chart(fig_df,use_container_width=True)

data = yf.download(ticker, start=start_date, end=end_date)

col1, col2, col3 = st.columns(3)
daily_change = data['Close'].iloc[-1] - data['Close'].iloc[-2]
col1.metric("daily change", str(round(data['Close'].iloc[-1],2)), str(round(daily_change,2)))

last_10_df = data.tail(10).sort_index(ascending=False).round(3)
fig_df = plotly_table(last_10_df)

st.write('##### Historical Data (last 10 days)')
st.plotly_chart(fig_df, use_container_width=True)

col1,col2,col3, col4, col5, col6 ,col7, col8, col9, col10, col11, col12 = st.columns(12)

num_period = ''
with col1:
    if st.button("5D"):
        num_period = '5d'
with col2:
    if st.button('1M'):
        num_period = '1mo'
with col3:
    if st.button('6M'):
        num_period = '6mo'
with col4:
    if st.button('YTD'):
        num_period = 'ytd'
with col5:
    if st.button('1y'):
        num_period = '1y'
with col6:
    if st.button('5y'):
        num_period = '5y'
with col7:
    if st.button('MAX'):
        num_period = 'max'


col1,col2, col3 = st.columns([1,1,4])
with col1:
    chart_type = st.selectbox('', ['Line', 'Candle'])
with col2:
    if chart_type == 'Candle':

        indicators = st.selectbox('',('RSI', 'MACD'))
    else:
        indicators = st.selectbox('',('RSI','Moving Average' ,'MACD'))

# Replace the problematic section in Stock_Analysis.py (around lines 85-115)

ticker_ = yf.Ticker(ticker)
data1 = ticker_.history(period='max')

# Use session state to track the selected period
if 'selected_period' not in st.session_state:
    st.session_state.selected_period = '1y'  # default period

if num_period != '':
    st.session_state.selected_period = num_period

# Use the selected period
current_period = st.session_state.selected_period

if chart_type == 'Candle' and indicators == 'RSI':
    st.plotly_chart(candlestick(data1, current_period), use_container_width=True)
    st.plotly_chart(RSI(data1, current_period), use_container_width=True)

elif chart_type == 'Candle' and indicators == 'MACD':
    st.plotly_chart(candlestick(data1, current_period), use_container_width=True)
    st.plotly_chart(MACD(data1, current_period), use_container_width=True)

elif chart_type == 'Line' and indicators == 'RSI':
    st.plotly_chart(close_chart(data1, current_period), use_container_width=True)
    st.plotly_chart(RSI(data1, current_period), use_container_width=True)

elif chart_type == 'Line' and indicators == 'Moving Average':
    st.plotly_chart(Moving_average(data1, current_period), use_container_width=True)

elif chart_type == 'Line' and indicators == 'MACD':
    st.plotly_chart(close_chart(data1, current_period), use_container_width=True)
    st.plotly_chart(MACD(data1, current_period), use_container_width=True)