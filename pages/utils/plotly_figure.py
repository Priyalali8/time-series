import plotly.graph_objects as go
import pandas_ta as pta
import dateutil
import datetime

def plotly_table(dataframe):
    headerColor = 'grey'
    rowEvenColor = '#f8fafd'
    rowOddColor = '#e1efff'
    fig = go.Figure(data=[go.Table(
    header=dict(
        values=["<b><b>"]+["<b>"+str(i)[:10]+"<b>" for i in dataframe.columns],
        line_color='#0078ff',fill_color='#0078ff',
        align='center',font=dict(color='white', size=15),height=35,
    ),
    cells=dict(
            values=[[str(i) for i in dataframe.index]] + [dataframe[col].tolist() for col in dataframe.columns],
            fill_color=[
                [rowOddColor if j % 2 else rowEvenColor for j in range(len(dataframe))]
                for _ in range(len(dataframe.columns) + 1)
            ],
            align='left',
            line_color='white',
            font=dict(color='black', size=15),
        )
    )])
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=400)

    return fig

def filter_data(dataframe, num_period):
    if num_period == '1M':
        date = dataframe.index[-1] - dateutil.relativedelta.relativedelta(months=1)
    elif num_period == '5d':
        date = dataframe.index[-1] - dateutil.relativedelta.relativedelta(days=5)
    elif num_period == '6mo':
        date = dataframe.index[-1] - dateutil.relativedelta.relativedelta(months=6)
    elif num_period == '1y':
        date = dataframe.index[-1] - dateutil.relativedelta.relativedelta(years=1)
    elif num_period == '5y':
        date = dataframe.index[-1] - dateutil.relativedelta.relativedelta(years=5)
    elif num_period == 'ytd':
        date = datetime.datetime(dataframe.index[-1].year, 1, 1)
    elif num_period == 'max':
        date = dataframe.index[0]
    else:
        date = dataframe.index[0]

    # Reset index to work with date filtering
    df_reset = dataframe.reset_index()
    filtered_df = df_reset[df_reset['Date'] >= date]
    return filtered_df.set_index('Date')

def close_chart(dataframe, num_period=False):
    if num_period:
        dataframe = filter_data(dataframe, num_period)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['Open'],
                             mode='lines', 
                             name='Open', line=dict(width=2,color='#5ab7ff')))
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['Close'],
                                mode='lines', 
                                name='Close', line=dict(width=2,color='black')))
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['High'],
                                mode='lines', 
                                name='High', line=dict(width=2,color='#0078ff')))
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['Low'],
                                mode='lines',
                                name='Low', line=dict(width=2,color='red')))
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_layout(height=500, margin=dict(l=0, r=20, t=20, b=0), 
                     plot_bgcolor='white', paper_bgcolor='#e1efff',
                     legend=dict(yanchor="top", xanchor="right"))
    return fig

def candlestick(dataframe, num_period):
    if num_period:
        dataframe = filter_data(dataframe, num_period)
    
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=dataframe.index,
                    open=dataframe['Open'],
                    high=dataframe['High'],
                    low=dataframe['Low'],
                    close=dataframe['Close']))
    
    fig.update_layout(showlegend=False, height=500, margin=dict(l=0, r=20, t=20, b=0), 
                     plot_bgcolor='white', paper_bgcolor='#e1efff')
    return fig

def RSI(dataframe, num_period):
    dataframe = dataframe.copy()
    dataframe['RSI'] = pta.rsi(dataframe['Close'])
    if num_period:
        dataframe = filter_data(dataframe, num_period)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dataframe.index, 
        y=dataframe['RSI'], name='RSI',
        line=dict(width=2, color='orange'),
    ))
    fig.add_trace(go.Scatter(
        x=dataframe.index, 
        y=[70]*len(dataframe), name='Overbought',
        line=dict(width=2, color='red', dash='dash'),
    ))
    fig.add_trace(go.Scatter(
        x=dataframe.index, 
        y=[30]*len(dataframe), name='Oversold',
        line=dict(width=2, color='#79da84', dash='dash'),
    ))

    fig.update_layout(yaxis=dict(range=[0,100]),
        height=200, plot_bgcolor='white', paper_bgcolor='#e1efff',
        margin=dict(l=0, r=20, t=20, b=0),
        legend=dict(orientation="h", yanchor="top", y=1.02, xanchor="right", x=1))
    return fig

def Moving_average(dataframe, num_period):
    dataframe = dataframe.copy()
    dataframe['SMA_50'] = pta.sma(dataframe['Close'], 50)
    if num_period:
        dataframe = filter_data(dataframe, num_period)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['Close'],
                        mode='lines', 
                        name='Close', line=dict(width=2, color='black')))
    fig.add_trace(go.Scatter(x=dataframe.index, y=dataframe['SMA_50'],
                        mode='lines',
                        name='SMA 50', line=dict(width=2, color='purple')))
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_layout(height=500, margin=dict(l=0, r=20, t=20, b=0), 
                     plot_bgcolor='white', paper_bgcolor='#e1efff',
                     legend=dict(yanchor="top", xanchor="right"))
    return fig

def MACD(dataframe, num_period):
    dataframe = dataframe.copy()
    # Calculate MACD
    macd_data = pta.macd(dataframe['Close'])
    dataframe['MACD'] = macd_data['MACD_12_26_9']
    dataframe['MACD_signal'] = macd_data['MACDs_12_26_9']
    dataframe['MACD_histogram'] = macd_data['MACDh_12_26_9']
    
    if num_period:
        dataframe = filter_data(dataframe, num_period)
    
    fig = go.Figure()
    
    # MACD line
    fig.add_trace(go.Scatter(
        x=dataframe.index, 
        y=dataframe['MACD'], 
        name='MACD',
        line=dict(width=2, color='blue')
    ))
    
    # Signal line
    fig.add_trace(go.Scatter(
        x=dataframe.index, 
        y=dataframe['MACD_signal'], 
        name='Signal',
        line=dict(width=2, color='red')
    ))
    
    # Histogram
    colors = ['green' if val >= 0 else 'red' for val in dataframe['MACD_histogram']]
    fig.add_trace(go.Bar(
        x=dataframe.index,
        y=dataframe['MACD_histogram'],
        name='Histogram',
        marker_color=colors,
        opacity=0.6
    ))
    
    fig.update_layout(
        height=200, 
        plot_bgcolor='white', 
        paper_bgcolor='#e1efff',
        margin=dict(l=0, r=20, t=20, b=0),
        legend=dict(orientation="h", yanchor="top", y=1.02, xanchor="right", x=1)
    )
    return fig

def Moving_Average_forcast(forecast):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=forecast.index[:-30], y=forecast['Close'].iloc[:-30],
                        mode='lines', 
                        name='Close Price', line=dict(width=2, color='black')))
    fig.add_trace(go.Scatter(x=forecast.index[-31:], y=forecast['Close'].iloc[-31:],
                        mode='lines', 
                        name='Future Close Price', line=dict(width=2, color='red')))
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_layout(height=500, margin=dict(l=0, r=20, t=20, b=0), 
                     plot_bgcolor='white', paper_bgcolor='#e1efff',
                     legend=dict(yanchor="top", xanchor="right"))
    return fig