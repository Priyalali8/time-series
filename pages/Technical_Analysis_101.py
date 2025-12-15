import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta

# Page config
st.set_page_config(
    page_title="Technical Analysis 101",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS matching the Trading App style
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * { font-family: 'Inter', sans-serif; }
    
    .stApp {
        background: linear-gradient(135deg, #346E87 0%, #21657B 30%, #9A9D9F 100%);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    }
    
    .main-header h1 { font-size: 3rem; font-weight: 800; margin-bottom: 0.5rem; }
    .main-header p { font-size: 1.2rem; opacity: 0.95; }
    
    .lesson-card {
        background: #F9F1FF;
        padding: 2rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 1px solid #e0e7ff;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
    }
    
    .lesson-card:hover {
        box-shadow: 0 6px 16px rgba(33, 101, 123, 0.3);
        transform: translateY(-2px);
    }
    
    .lesson-title {
        color: #1a365d;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .lesson-content { color: #2d3748; font-size: 1rem; line-height: 1.8; }
    
    .concept-box {
        background: linear-gradient(135deg, #7986cb 0%, #5c6bc0 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }
    
    .concept-box h3 { margin-top: 0; font-size: 1.3rem; font-weight: 600; }
    
    .tip-box {
        background: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 6px;
        margin: 1rem 0;
        color: #155724;
    }
    
    .warning-box {
        background: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 6px;
        margin: 1rem 0;
        color: #856404;
    }
    
    .indicator-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e0e7ff;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    
    .indicator-header {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin-bottom: 1rem;
    }
    
    .indicator-icon { font-size: 2rem; }
    .indicator-name { color: #1a365d; font-size: 1.4rem; font-weight: 700; }
    
    .pattern-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .pattern-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e0e7ff;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .pattern-card:hover {
        border-color: #7986cb;
        box-shadow: 0 4px 12px rgba(121, 134, 203, 0.3);
    }
    
    .pattern-icon { font-size: 3rem; margin-bottom: 0.5rem; }
    
    .quiz-container {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 12px;
        margin: 2rem 0;
        border: 2px solid #dee2e6;
    }
    
    .progress-bar {
        background: #e9ecef;
        border-radius: 10px;
        height: 10px;
        margin: 1rem 0;
        overflow: hidden;
    }
    
    .progress-fill {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        height: 100%;
        transition: width 0.3s ease;
    }
    
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        border-radius: 10px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.4);
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="main-header">
        <h1>📊 Technical Analysis 101</h1>
        <p>Master chart patterns, indicators, and technical trading signals</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("📚 Course Navigation")
lesson = st.sidebar.radio(
    "Select Lesson:",
    ["🎯 Introduction", "📈 Chart Types & Patterns", "📊 Technical Indicators",
     "🎨 Candlestick Patterns", "📉 Support & Resistance", "🔍 Volume Analysis",
     "🎓 Interactive Demo", "✅ Quiz & Practice"]
)

# Helper function to generate sample data
def generate_sample_data(days=100, trend='up'):
    np.random.seed(42)
    dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
    
    if trend == 'up':
        base = np.linspace(100, 150, days)
    elif trend == 'down':
        base = np.linspace(150, 100, days)
    else:
        base = np.ones(days) * 125
    
    noise = np.random.normal(0, 3, days)
    close = base + noise
    high = close + np.random.uniform(1, 5, days)
    low = close - np.random.uniform(1, 5, days)
    open_price = close + np.random.uniform(-2, 2, days)
    volume = np.random.randint(1000000, 5000000, days)
    
    return pd.DataFrame({
        'Date': dates, 'Open': open_price, 'High': high,
        'Low': low, 'Close': close, 'Volume': volume
    })

# Lesson 1: Introduction
if lesson == "🎯 Introduction":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">🎯 What is Technical Analysis?</div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="lesson-content">
            <p><strong>Technical Analysis</strong> is the study of historical market data, primarily price and volume, 
            to forecast future price movements. Unlike fundamental analysis, which focuses on a company's financial health, 
            technical analysis assumes that all known information is already reflected in the price.</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="concept-box">
            <h3>🔑 Three Core Principles</h3>
            <ol style="margin-left: 1.5rem; line-height: 2;">
                <li><strong>Price Discounts Everything:</strong> All information is reflected in the price</li>
                <li><strong>Price Moves in Trends:</strong> Prices tend to move in identifiable trends</li>
                <li><strong>History Repeats Itself:</strong> Market psychology causes patterns to recur</li>
            </ol>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="tip-box">
                <strong>💡 Pro Tip:</strong> Technical analysis works best when combined with proper risk management.
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="warning-box">
                <strong>⚠️ Important:</strong> No indicator guarantees success. Always use stop losses.
            </div>
        """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">✅</span>
                    <span class="indicator-name">Benefits</span>
                </div>
                <ul style="margin-left: 1.5rem; line-height: 1.8;">
                    <li>Works across all timeframes</li>
                    <li>Identifies entry and exit points</li>
                    <li>Applicable to all markets</li>
                    <li>Helps manage risk effectively</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">⚠️</span>
                    <span class="indicator-name">Limitations</span>
                </div>
                <ul style="margin-left: 1.5rem; line-height: 1.8;">
                    <li>Subject to interpretation</li>
                    <li>False signals can occur</li>
                    <li>Doesn't predict sudden events</li>
                    <li>Requires practice and discipline</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

# Lesson 2: Chart Types & Patterns
elif lesson == "📈 Chart Types & Patterns":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">📈 Understanding Chart Types</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    chart_type = st.selectbox("Select Chart Type:", ["Line Chart", "Bar Chart", "Candlestick Chart"])
    df = generate_sample_data(30)
    
    if chart_type == "Line Chart":
        st.markdown("""
            <div class="concept-box">
                <h3>📉 Line Chart</h3>
                <p>The simplest chart type connecting closing prices over time.</p>
            </div>
        """, unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], mode='lines', name='Close',
                                line=dict(color='#667eea', width=3)))
    elif chart_type == "Bar Chart":
        st.markdown("""
            <div class="concept-box">
                <h3>📊 Bar Chart (OHLC)</h3>
                <p>Shows Open, High, Low, and Close prices for each period.</p>
            </div>
        """, unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Ohlc(x=df['Date'], open=df['Open'], high=df['High'],
                              low=df['Low'], close=df['Close'], name='OHLC'))
    else:
        st.markdown("""
            <div class="concept-box">
                <h3>🕯️ Candlestick Chart</h3>
                <p>The most popular chart type among traders showing open-close and high-low ranges.</p>
            </div>
        """, unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                     low=df['Low'], close=df['Close'], name='Price'))
    
    fig.update_layout(title=f"{chart_type} Example", xaxis_title="Date",
                     yaxis_title="Price ($)", height=400, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
        <div class="pattern-grid">
            <div class="pattern-card">
                <div class="pattern-icon">📈</div>
                <h4>Head & Shoulders</h4>
                <p>Reversal pattern signaling trend change</p>
            </div>
            <div class="pattern-card">
                <div class="pattern-icon">📊</div>
                <h4>Double Top/Bottom</h4>
                <p>Price tests level twice before reversing</p>
            </div>
            <div class="pattern-card">
                <div class="pattern-icon">🔺</div>
                <h4>Triangle</h4>
                <p>Continuation pattern with breakout potential</p>
            </div>
            <div class="pattern-card">
                <div class="pattern-icon">📉</div>
                <h4>Cup & Handle</h4>
                <p>Bullish continuation pattern</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

# Lesson 3: Technical Indicators
elif lesson == "📊 Technical Indicators":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">📊 Popular Technical Indicators</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    indicator_type = st.selectbox("Select Indicator:", ["Moving Averages", "RSI", "Bollinger Bands"])
    df = generate_sample_data(100, 'up')
    
    if indicator_type == "Moving Averages":
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">📈</span>
                    <span class="indicator-name">Moving Averages (MA)</span>
                </div>
                <p><strong>Purpose:</strong> Smooth out price data to identify trend direction</p>
                <p><strong>Usage:</strong> Price above MA → Uptrend | Below MA → Downtrend</p>
            </div>
        """, unsafe_allow_html=True)
        
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                     low=df['Low'], close=df['Close'], name='Price'))
        fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_20'], name='SMA 20',
                                line=dict(color='orange', width=2)))
        fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_50'], name='SMA 50',
                                line=dict(color='blue', width=2)))
        fig.update_layout(title="Moving Averages", height=500, template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
            <div class="tip-box">
                <strong>💡 Golden Cross:</strong> When short-term MA crosses above long-term MA = bullish signal.
            </div>
        """, unsafe_allow_html=True)
    
    elif indicator_type == "RSI":
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">⚡</span>
                    <span class="indicator-name">RSI (Relative Strength Index)</span>
                </div>
                <p><strong>Range:</strong> 0 to 100</p>
                <p><strong>Signals:</strong> Above 70 = Overbought | Below 30 = Oversold</p>
            </div>
        """, unsafe_allow_html=True)
        
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        fig = make_subplots(rows=2, cols=1, row_heights=[0.7, 0.3], vertical_spacing=0.1)
        fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                     low=df['Low'], close=df['Close'], name='Price'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['Date'], y=df['RSI'], name='RSI',
                                line=dict(color='purple', width=2)), row=2, col=1)
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
        fig.update_layout(height=600, template="plotly_white", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    else:  # Bollinger Bands
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">🌊</span>
                    <span class="indicator-name">Bollinger Bands</span>
                </div>
                <p><strong>Purpose:</strong> Measure market volatility</p>
                <p><strong>Signals:</strong> Price at upper band = potential sell | Lower band = potential buy</p>
            </div>
        """, unsafe_allow_html=True)
        
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        df['BB_Std'] = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (df['BB_Std'] * 2)
        df['BB_Lower'] = df['BB_Middle'] - (df['BB_Std'] * 2)
        
        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                     low=df['Low'], close=df['Close'], name='Price'))
        fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Upper'], name='Upper',
                                line=dict(color='red', width=1, dash='dash')))
        fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Middle'], name='Middle',
                                line=dict(color='blue', width=2)))
        fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Lower'], name='Lower',
                                line=dict(color='green', width=1, dash='dash')))
        fig.update_layout(title="Bollinger Bands", height=500, template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)

# Lesson 4: Candlestick Patterns
elif lesson == "🎨 Candlestick Patterns":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">🕯️ Candlestick Patterns</div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="lesson-content">
            <p>Candlestick patterns provide insight into market psychology and the battle between bulls and bears.</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    pattern_category = st.selectbox("Select Pattern Type:", ["Bullish Patterns", "Bearish Patterns", "Neutral Patterns"])
    
    if pattern_category == "Bullish Patterns":
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🟢</span>
                        <span class="indicator-name">Hammer</span>
                    </div>
                    <p><strong>Appearance:</strong> Small body at top, long lower wick</p>
                    <p><strong>Signal:</strong> Bullish reversal after downtrend</p>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🟢</span>
                        <span class="indicator-name">Bullish Engulfing</span>
                    </div>
                    <p><strong>Appearance:</strong> Large green candle engulfing previous red</p>
                    <p><strong>Signal:</strong> Strong bullish reversal</p>
                </div>
            """, unsafe_allow_html=True)
        
        col3, col4 = st.columns(2)
        with col3:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🟢</span>
                        <span class="indicator-name">Morning Star</span>
                    </div>
                    <p><strong>Appearance:</strong> 3-candle: red, small body, large green</p>
                    <p><strong>Signal:</strong> Strong bullish reversal</p>
                </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🟢</span>
                        <span class="indicator-name">Piercing Line</span>
                    </div>
                    <p><strong>Appearance:</strong> Green candle opens below, closes above midpoint</p>
                    <p><strong>Signal:</strong> Bullish reversal signal</p>
                </div>
            """, unsafe_allow_html=True)
    
    elif pattern_category == "Bearish Patterns":
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🔴</span>
                        <span class="indicator-name">Shooting Star</span>
                    </div>
                    <p><strong>Appearance:</strong> Small body at bottom, long upper wick</p>
                    <p><strong>Signal:</strong> Bearish reversal after uptrend</p>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🔴</span>
                        <span class="indicator-name">Bearish Engulfing</span>
                    </div>
                    <p><strong>Appearance:</strong> Large red candle engulfing previous green</p>
                    <p><strong>Signal:</strong> Strong bearish reversal</p>
                </div>
            """, unsafe_allow_html=True)
        
        col3, col4 = st.columns(2)
        with col3:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🔴</span>
                        <span class="indicator-name">Evening Star</span>
                    </div>
                    <p><strong>Appearance:</strong> 3-candle: green, small body, large red</p>
                    <p><strong>Signal:</strong> Strong bearish reversal</p>
                </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">🔴</span>
                        <span class="indicator-name">Dark Cloud Cover</span>
                    </div>
                    <p><strong>Appearance:</strong> Red candle opens above, closes below midpoint</p>
                    <p><strong>Signal:</strong> Bearish reversal signal</p>
                </div>
            """, unsafe_allow_html=True)
    
    else:  # Neutral Patterns
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">⚪</span>
                        <span class="indicator-name">Doji</span>
                    </div>
                    <p><strong>Appearance:</strong> Tiny body, open = close</p>
                    <p><strong>Signal:</strong> Indecision, potential reversal</p>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
                <div class="indicator-card">
                    <div class="indicator-header">
                        <span class="indicator-icon">⚪</span>
                        <span class="indicator-name">Spinning Top</span>
                    </div>
                    <p><strong>Appearance:</strong> Small body, long wicks both sides</p>
                    <p><strong>Signal:</strong> Market indecision</p>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="tip-box">
            <strong>💡 Confirmation is Key:</strong> Always wait for the next candle to confirm the pattern.
        </div>
    """, unsafe_allow_html=True)

# Lesson 5: Support & Resistance
elif lesson == "📉 Support & Resistance":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">📉 Support & Resistance Levels</div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="lesson-content">
            <p><strong>Support:</strong> A "floor" where buying interest prevents further decline.</p>
            <p><strong>Resistance:</strong> A "ceiling" where selling pressure prevents further rise.</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    df = generate_sample_data(60, 'neutral')
    support_level = df['Close'].min() + 5
    resistance_level = df['Close'].max() - 5
    
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                 low=df['Low'], close=df['Close'], name='Price'))
    fig.add_hline(y=support_level, line_dash="solid", line_color="green", line_width=3,
                  annotation_text="Support", annotation_position="right")
    fig.add_hline(y=resistance_level, line_dash="solid", line_color="red", line_width=3,
                  annotation_text="Resistance", annotation_position="right")
    fig.update_layout(title="Support & Resistance Example", height=500, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="concept-box">
                <h3>🟢 How to Use Support</h3>
                <ul style="margin-left: 1.5rem;">
                    <li>Buy opportunities near support</li>
                    <li>Place stop losses below support</li>
                    <li>Broken support becomes resistance</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="concept-box">
                <h3>🔴 How to Use Resistance</h3>
                <ul style="margin-left: 1.5rem;">
                    <li>Sell opportunities near resistance</li>
                    <li>Place profit targets at resistance</li>
                    <li>Broken resistance becomes support</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

# Lesson 6: Volume Analysis
elif lesson == "🔍 Volume Analysis":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">🔍 Understanding Volume</div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="lesson-content">
            <p>Volume represents the number of shares traded. It confirms the strength of price movements.</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    df = generate_sample_data(80, 'up')
    
    fig = make_subplots(rows=2, cols=1, row_heights=[0.7, 0.3], vertical_spacing=0.05)
    fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                 low=df['Low'], close=df['Close'], name='Price'), row=1, col=1)
    colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' for i in range(len(df))]
    fig.add_trace(go.Bar(x=df['Date'], y=df['Volume'], name='Volume', marker_color=colors), row=2, col=1)
    fig.update_layout(height=600, template="plotly_white", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">📊</span>
                    <span class="indicator-name">High Volume Signals</span>
                </div>
                <ul style="margin-left: 1.5rem;">
                    <li><strong>With uptrend:</strong> Strong buying</li>
                    <li><strong>With downtrend:</strong> Strong selling</li>
                    <li><strong>At breakout:</strong> Confirms the move</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="indicator-card">
                <div class="indicator-header">
                    <span class="indicator-icon">📉</span>
                    <span class="indicator-name">Low Volume Signals</span>
                </div>
                <ul style="margin-left: 1.5rem;">
                    <li><strong>With uptrend:</strong> Weak, unsustainable</li>
                    <li><strong>At breakout:</strong> False breakout likely</li>
                    <li><strong>In range:</strong> Consolidation</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

# Lesson 7: Interactive Demo
elif lesson == "🎓 Interactive Demo":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">🎓 Interactive Technical Analysis Demo</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        trend_type = st.selectbox("Trend Type:", ["Uptrend", "Downtrend", "Sideways"])
        trend_map = {"Uptrend": "up", "Downtrend": "down", "Sideways": "neutral"}
    with col2:
        timeframe = st.slider("Days:", 30, 200, 100)
    with col3:
        show_volume = st.checkbox("Show Volume", value=True)
    
    df = generate_sample_data(timeframe, trend_map[trend_type])
    
    st.markdown("### Select Indicators:")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        show_sma = st.checkbox("SMA (20, 50)")
    with col2:
        show_bb = st.checkbox("Bollinger Bands")
    with col3:
        show_rsi = st.checkbox("RSI")
    with col4:
        show_macd = st.checkbox("MACD")
    
    if show_sma:
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
    if show_bb:
        df['BB_Mid'] = df['Close'].rolling(window=20).mean()
        df['BB_Std'] = df['Close'].rolling(window=20).std()
        df['BB_Up'] = df['BB_Mid'] + (df['BB_Std'] * 2)
        df['BB_Low'] = df['BB_Mid'] - (df['BB_Std'] * 2)
    if show_rsi:
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        df['RSI'] = 100 - (100 / (1 + gain / loss))
    if show_macd:
        df['MACD'] = df['Close'].ewm(span=12).mean() - df['Close'].ewm(span=26).mean()
        df['Signal'] = df['MACD'].ewm(span=9).mean()
    
    subplot_count = 1 + show_volume + show_rsi + show_macd
    heights = [0.5] + [0.5/(subplot_count-1)]*(subplot_count-1) if subplot_count > 1 else [1]
    
    fig = make_subplots(rows=subplot_count, cols=1, row_heights=heights, vertical_spacing=0.05)
    fig.add_trace(go.Candlestick(x=df['Date'], open=df['Open'], high=df['High'],
                                 low=df['Low'], close=df['Close'], name='Price'), row=1, col=1)
    
    if show_sma:
        fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_20'], name='SMA 20',
                                line=dict(color='orange', width=2)), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_50'], name='SMA 50',
                                line=dict(color='blue', width=2)), row=1, col=1)
    if show_bb:
        fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Up'], name='BB Upper',
                                line=dict(color='red', dash='dash')), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Low'], name='BB Lower',
                                line=dict(color='green', dash='dash')), row=1, col=1)
    
    row = 2
    if show_volume:
        colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' for i in range(len(df))]
        fig.add_trace(go.Bar(x=df['Date'], y=df['Volume'], marker_color=colors, showlegend=False), row=row, col=1)
        row += 1
    if show_rsi:
        fig.add_trace(go.Scatter(x=df['Date'], y=df['RSI'], line=dict(color='purple'), showlegend=False), row=row, col=1)
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=row, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=row, col=1)
        row += 1
    if show_macd:
        fig.add_trace(go.Scatter(x=df['Date'], y=df['MACD'], line=dict(color='blue'), showlegend=False), row=row, col=1)
        fig.add_trace(go.Scatter(x=df['Date'], y=df['Signal'], line=dict(color='red'), showlegend=False), row=row, col=1)
    
    fig.update_layout(height=700, template="plotly_white", xaxis_rangeslider_visible=False)
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        latest = df['Close'].iloc[-1]
        prev = df['Close'].iloc[-2]
        st.metric("Current Price", f"${latest:.2f}", f"{((latest-prev)/prev)*100:+.2f}%")
    with col2:
        st.metric("Trend", trend_type)
    with col3:
        avg_vol = df['Volume'].mean()
        cur_vol = df['Volume'].iloc[-1]
        status = "High" if cur_vol > avg_vol * 1.2 else "Low" if cur_vol < avg_vol * 0.8 else "Normal"
        st.metric("Volume", status)

# Lesson 8: Quiz & Practice
elif lesson == "✅ Quiz & Practice":
    st.markdown('<div class="lesson-card">', unsafe_allow_html=True)
    st.markdown('<div class="lesson-title">✅ Test Your Knowledge</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
    if 'quiz_submitted' not in st.session_state:
        st.session_state.quiz_submitted = False
    
    with st.form("quiz_form"):
        q1 = st.radio("1. RSI measures:", ["Volume", "Momentum/overbought-oversold", "Moving averages", "Support"])
        q2 = st.radio("2. A 'Hammer' pattern is:", ["Bearish", "Bullish", "Neutral", "None"])
        q3 = st.radio("3. Broken resistance becomes:", ["Weaker", "New support", "Invalid", "Nothing"])
        q4 = st.radio("4. Golden Cross indicates:", ["Bearish", "Bullish", "Neutral", "Volatility"])
        q5 = st.radio("5. Bollinger Bands measure:", ["Volume", "Volatility", "Support", "Resistance"])
        q6 = st.radio("6. High volume in decline means:", ["Weak selling", "Strong selling", "Buy now", "Nothing"])
        q7 = st.radio("7. A 'Doji' indicates:", ["Bullish", "Bearish", "Indecision", "Momentum"])
        q8 = st.radio("8. Moving averages identify:", ["Exact prices", "Trend direction", "Profits", "All"])
        
        if st.form_submit_button("Submit Quiz 🎯"):
            answers = {"q1": "Momentum/overbought-oversold", "q2": "Bullish", "q3": "New support",
                      "q4": "Bullish", "q5": "Volatility", "q6": "Strong selling",
                      "q7": "Indecision", "q8": "Trend direction"}
            user = {"q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5, "q6": q6, "q7": q7, "q8": q8}
            st.session_state.quiz_score = sum(1 for k in answers if user[k] == answers[k])
            st.session_state.quiz_submitted = True
    
    if st.session_state.quiz_submitted:
        score = st.session_state.quiz_score
        pct = (score / 8) * 100
        st.markdown(f"""
            <div style="margin-top: 2rem;">
                <h3 style="text-align: center; color: #1a365d;">Score: {score}/8 ({pct:.0f}%)</h3>
                <div class="progress-bar"><div class="progress-fill" style="width: {pct}%;"></div></div>
            </div>
        """, unsafe_allow_html=True)
        
        if pct >= 80:
            st.markdown('<div class="concept-box"><h3>🎉 Excellent!</h3><p>Strong understanding!</p></div>', unsafe_allow_html=True)
        elif pct >= 60:
            st.markdown('<div class="tip-box"><strong>👍 Good Job!</strong> Review and try again.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="warning-box"><strong>📚 Keep Learning!</strong> Review the lessons.</div>', unsafe_allow_html=True)
        
        if st.button("🔄 Retake Quiz"):
            st.session_state.quiz_submitted = False
            st.rerun()
    
    st.markdown("---")
    st.markdown("""
        <div class="lesson-card">
            <div class="lesson-title">💪 Practice Exercises</div>
            <ol style="margin-left: 1.5rem; line-height: 2;">
                <li>Review 50 charts for candlestick patterns</li>
                <li>Practice with a demo account</li>
                <li>Apply multiple indicators to compare signals</li>
                <li>Mark support/resistance on 10 stocks</li>
                <li>Analyze volume during price movements</li>
            </ol>
        </div>
    """, unsafe_allow_html=True)

# Back to Home button
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("⬅️ Back to Trading Platform", use_container_width=True):
        st.switch_page("Trading_App.py")

# Footer
st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #EEF8F7; margin-top: 2rem;">
        <p><strong>Disclaimer:</strong> Educational content only. Not investment advice.</p>
        <p>© 2025 TradeAnalytics Pro - Technical Analysis 101</p>
    </div>
""", unsafe_allow_html=True)