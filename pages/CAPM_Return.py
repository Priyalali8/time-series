#importing libraries
import pandas as pd
import yfinance as yf
import streamlit as st
import datetime
import CAPM.capm_function as cf
import pandas_datareader.data as web

st .set_page_config(page_title="CAPM", 
    page_icon ="chart_with_upwards_trend",
    layout="wide")

st.title("Capital Asset Pricing Model")

# getting input from user

col1, col2 = st.columns([1,1])
with col1:

    stocks_list=st.multiselect("choose 4 stock",("AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "JPM"),["AAPL", "TSLA", "GOOGL", "AMZN"])
with col2:
    year = st.number_input("Number of years",min_value=1, max_value=10)

# downloading data for SP500
try:
    end = datetime.date.today()
    start = datetime.date(datetime.date.today().year - year, datetime.date.today().month, datetime.date.today().day)
    SP500 = web.DataReader(['SP500'],'fred', start, end)

    stocks_df = pd.DataFrame()

    for stock in stocks_list:
        data =yf.download(stock, period = f'{year}y')
        stocks_df[f'{stock}'] = data['Close']

    stocks_df.reset_index(inplace=True)
    SP500.reset_index(inplace=True)
    SP500.columns = ['Date', 'SP500']

    stocks_df['Date'] = stocks_df['Date'].astype('datetime64[ns]')
    stocks_df['Date'] = stocks_df['Date'].apply(lambda x:str(x)[:10])
    stocks_df['Date'] = pd.to_datetime(stocks_df['Date'])
    stocks_df = pd.merge(stocks_df, SP500, on='Date', how='inner')

    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("### Dataframe head")
        st.dataframe(stocks_df.head(),use_container_width=True)
    with col2:
        st.markdown("### Dataframe tail")
        st.dataframe(stocks_df.tail(),use_container_width=True)
        st.dataframe(stocks_df)


    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("### Price of all the stocks")
        st.plotly_chart(cf.interactive_plot(stocks_df))
    with col2:
        st.markdown("### Price of all the stocks ( After Normalization )")
        st.plotly_chart(cf.interactive_plot(cf.normalize(stocks_df)))

    stocks_daily_return = cf.daily_return(stocks_df)
    print(stocks_daily_return.head())

    beta = {}
    alpha = {}

    for i in stocks_daily_return.columns:
        if i != 'Date' and i != 'SP500':
            b, a = cf.calculate_beta(stocks_daily_return, i)
            beta[i] = b
            alpha[i] = a

    print(beta, alpha)

    beta_df = pd.DataFrame(columns=['Stock', 'Beta value'])
    beta_df['Stock'] = beta.keys()
    beta_df['Beta value'] = [str(round(i,2)) for i in beta.values()]

    with col1:
        st.markdown("### calculated beta values")
        st.dataframe(beta_df,use_container_width=True)

    rf =  0
    rm = stocks_daily_return['SP500'].mean()*252

    return_df = pd.DataFrame()
    return_value = []
    for stock, value in beta.items():
        return_value.append(str(round(rf + value * (rm - rf),2)))
    return_df['stock'] = stocks_list
    return_df[' return Value'] = return_value
    with col2:
        st.markdown("### calculated return using CAPM")
        st.dataframe(return_df,use_container_width=True)
except:
    st.write("please select vail inputs")