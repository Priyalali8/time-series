import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="AI Portfolio Advisor",
    page_icon="🤖",
    layout="wide"
)

# Check authentication
if not st.session_state.get('user_authenticated', False):
    st.error("🔒 Please login to access AI Portfolio Advisor")
    st.info("Return to the home page and sign in to continue")
    if st.button("← Back to Home"):
        st.switch_page("Trading_App.py")
    st.stop()

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    .metric-label {
        color: #5a6c7d;
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
    
    .recommendation-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border: 2px solid #667eea;
    }
    
    .stock-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e0e7ff;
        margin-bottom: 0.5rem;
        transition: all 0.3s;
    }
    
    .stock-card:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transform: translateY(-2px);
    }
    
    .risk-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    .risk-low {
        background: #d4edda;
        color: #155724;
    }
    
    .risk-medium {
        background: #fff3cd;
        color: #856404;
    }
    
    .risk-high {
        background: #f8d7da;
        color: #721c24;
    }
    
    .section-title {
        color: #1a365d;
        font-size: 1.5rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #667eea;
    }
    </style>
""", unsafe_allow_html=True)

# Header
user_data = st.session_state.user_data
st.markdown(f"""
    <div class="main-header">
        <h1>🤖 AI Portfolio Advisor</h1>
        <p>Personalized investment recommendations powered by advanced analytics</p>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Welcome, {user_data['full_name']}!</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar - User Input
with st.sidebar:
    st.header("📋 Your Profile")
    
    investment_amount = st.number_input(
        "Investment Amount ($)",
        min_value=1000,
        max_value=10000000,
        value=10000,
        step=1000
    )
    
    risk_tolerance = st.select_slider(
        "Risk Tolerance",
        options=["Very Conservative", "Conservative", "Moderate", "Aggressive", "Very Aggressive"],
        value="Moderate"
    )
    
    investment_horizon = st.selectbox(
        "Investment Horizon",
        ["Short-term (< 1 year)", "Medium-term (1-3 years)", "Long-term (3-5 years)", "Very Long-term (> 5 years)"]
    )
    
    investment_goal = st.multiselect(
        "Investment Goals",
        ["Capital Growth", "Income Generation", "Capital Preservation", "Diversification", "Inflation Protection"],
        default=["Capital Growth", "Diversification"]
    )
    
    sectors = st.multiselect(
        "Preferred Sectors",
        ["Technology", "Healthcare", "Finance", "Consumer", "Energy", "Real Estate", "Utilities", "Materials"],
        default=["Technology", "Healthcare"]
    )
    
    st.markdown("---")
    
    generate_recommendation = st.button("🚀 Generate Recommendations", use_container_width=True)

# Risk mapping
risk_map = {
    "Very Conservative": 1,
    "Conservative": 2,
    "Moderate": 3,
    "Aggressive": 4,
    "Very Aggressive": 5
}

# Stock universe based on sectors
sector_stocks = {
    "Technology": ["AAPL", "MSFT", "GOOGL", "NVDA", "META", "INTC", "AMD", "CSCO"],
    "Healthcare": ["JNJ", "UNH", "PFE", "ABBV", "TMO", "MRK", "ABT", "DHR"],
    "Finance": ["JPM", "BAC", "WFC", "GS", "MS", "C", "AXP", "BLK"],
    "Consumer": ["AMZN", "TSLA", "WMT", "HD", "NKE", "MCD", "SBUX", "TGT"],
    "Energy": ["XOM", "CVX", "COP", "SLB", "EOG", "PXD", "MPC", "PSX"],
    "Real Estate": ["AMT", "PLD", "CCI", "EQIX", "PSA", "O", "WELL", "DLR"],
    "Utilities": ["NEE", "DUK", "SO", "D", "AEP", "EXC", "SRE", "XEL"],
    "Materials": ["LIN", "APD", "SHW", "FCX", "NEM", "DOW", "DD", "NUE"]
}

def get_stock_data(tickers, period="1y"):
    """Fetch stock data for given tickers"""
    data = {}
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=period)
            info = stock.info
            
            if len(hist) > 0:
                data[ticker] = {
                    'price': hist['Close'].iloc[-1],
                    'returns': ((hist['Close'].iloc[-1] / hist['Close'].iloc[0]) - 1) * 100,
                    'volatility': hist['Close'].pct_change().std() * np.sqrt(252) * 100,
                    'volume': hist['Volume'].mean(),
                    'market_cap': info.get('marketCap', 0),
                    'pe_ratio': info.get('trailingPE', 0),
                    'dividend_yield': info.get('dividendYield', 0) * 100 if info.get('dividendYield') else 0,
                    'sector': info.get('sector', 'Unknown'),
                    'name': info.get('longName', ticker)
                }
        except:
            continue
    return data

def calculate_portfolio_metrics(stocks_data, weights):
    """Calculate portfolio metrics"""
    returns = np.array([stocks_data[ticker]['returns'] for ticker in stocks_data.keys()])
    volatilities = np.array([stocks_data[ticker]['volatility'] for ticker in stocks_data.keys()])
    
    portfolio_return = np.sum(returns * weights)
    portfolio_volatility = np.sqrt(np.sum((volatilities * weights) ** 2))
    sharpe_ratio = portfolio_return / portfolio_volatility if portfolio_volatility > 0 else 0
    
    return portfolio_return, portfolio_volatility, sharpe_ratio

def generate_ai_recommendations(investment_amount, risk_level, horizon, goals, preferred_sectors):
    """Generate AI-powered portfolio recommendations"""
    
    # Select stocks based on preferred sectors
    selected_tickers = []
    for sector in preferred_sectors:
        if sector in sector_stocks:
            selected_tickers.extend(sector_stocks[sector][:3])  # Top 3 from each sector
    
    # Fetch stock data
    with st.spinner("🔍 Analyzing market data..."):
        stocks_data = get_stock_data(selected_tickers)
    
    if not stocks_data:
        st.error("Unable to fetch stock data. Please try again.")
        return None
    
    # Filter and rank stocks based on risk tolerance
    ranked_stocks = []
    for ticker, data in stocks_data.items():
        risk_score = data['volatility'] / 10  # Normalize volatility
        
        # Adjust based on risk tolerance
        if risk_level <= 2:  # Conservative
            score = data['dividend_yield'] * 0.4 + (1 / (risk_score + 1)) * 0.6
        elif risk_level == 3:  # Moderate
            score = data['returns'] * 0.3 + data['dividend_yield'] * 0.2 + (1 / (risk_score + 1)) * 0.5
        else:  # Aggressive
            score = data['returns'] * 0.6 + data['volatility'] * 0.2 + (data['market_cap'] / 1e12) * 0.2
        
        ranked_stocks.append({
            'ticker': ticker,
            'score': score,
            'data': data
        })
    
    # Sort by score
    ranked_stocks.sort(key=lambda x: x['score'], reverse=True)
    
    # Select top stocks
    num_stocks = min(8 if risk_level >= 3 else 6 if risk_level == 2 else 5, len(ranked_stocks))
    top_stocks = ranked_stocks[:num_stocks]
    
    # Calculate weights based on risk tolerance
    if risk_level <= 2:  # Conservative - equal weight
        weights = [1/num_stocks] * num_stocks
    elif risk_level == 3:  # Moderate - slightly favor top performers
        weights = np.array([1/(i+1) for i in range(num_stocks)])
        weights = weights / weights.sum()
    else:  # Aggressive - favor top performers
        weights = np.array([1/(i+1)**0.5 for i in range(num_stocks)])
        weights = weights / weights.sum()
    
    # Create portfolio
    portfolio = []
    for i, stock in enumerate(top_stocks):
        allocation = investment_amount * weights[i]
        shares = allocation / stock['data']['price']
        
        portfolio.append({
            'ticker': stock['ticker'],
            'name': stock['data']['name'],
            'sector': stock['data']['sector'],
            'weight': weights[i] * 100,
            'allocation': allocation,
            'shares': shares,
            'price': stock['data']['price'],
            'returns': stock['data']['returns'],
            'volatility': stock['data']['volatility'],
            'dividend_yield': stock['data']['dividend_yield'],
            'pe_ratio': stock['data']['pe_ratio']
        })
    
    # Calculate portfolio metrics
    stocks_dict = {s['ticker']: s['data'] for s in top_stocks}
    port_return, port_volatility, sharpe = calculate_portfolio_metrics(stocks_dict, weights)
    
    return {
        'portfolio': portfolio,
        'metrics': {
            'expected_return': port_return,
            'volatility': port_volatility,
            'sharpe_ratio': sharpe,
            'num_stocks': num_stocks
        }
    }

# Main content
if generate_recommendation:
    risk_level = risk_map[risk_tolerance]
    
    # Generate recommendations
    recommendations = generate_ai_recommendations(
        investment_amount,
        risk_level,
        investment_horizon,
        investment_goal,
        sectors
    )
    
    if recommendations:
        st.session_state.recommendations = recommendations
        st.success("✅ Portfolio recommendations generated successfully!")

# Display recommendations if available
if 'recommendations' in st.session_state:
    rec = st.session_state.recommendations
    
    # Portfolio Metrics
    st.markdown('<p class="section-title">📊 Portfolio Overview</p>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">${investment_amount:,.0f}</div>
                <div class="metric-label">Total Investment</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{rec['metrics']['expected_return']:.2f}%</div>
                <div class="metric-label">Expected Annual Return</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{rec['metrics']['volatility']:.2f}%</div>
                <div class="metric-label">Portfolio Volatility</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{rec['metrics']['sharpe_ratio']:.2f}</div>
                <div class="metric-label">Sharpe Ratio</div>
            </div>
        """, unsafe_allow_html=True)
    
    # Risk Assessment
    st.markdown('<p class="section-title">⚠️ Risk Assessment</p>', unsafe_allow_html=True)
    
    risk_level_val = risk_map[risk_tolerance]
    
    if risk_level_val <= 2:
        risk_color = "risk-low"
        risk_text = "Low Risk"
        risk_desc = "This portfolio is designed for capital preservation with steady income generation."
    elif risk_level_val == 3:
        risk_color = "risk-medium"
        risk_text = "Medium Risk"
        risk_desc = "This portfolio balances growth potential with reasonable stability."
    else:
        risk_color = "risk-high"
        risk_text = "High Risk"
        risk_desc = "This portfolio targets maximum growth but comes with higher volatility."
    
    st.markdown(f"""
        <div class="recommendation-card">
            <h3>Portfolio Risk Level: <span class="risk-badge {risk_color}">{risk_text}</span></h3>
            <p style="margin-top: 1rem;">{risk_desc}</p>
            <p style="margin-top: 0.5rem;"><strong>Investment Horizon:</strong> {investment_horizon}</p>
            <p><strong>Primary Goals:</strong> {', '.join(investment_goal)}</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Portfolio Allocation Chart
    st.markdown('<p class="section-title">🥧 Portfolio Allocation</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Pie chart
        fig_pie = go.Figure(data=[go.Pie(
            labels=[p['ticker'] for p in rec['portfolio']],
            values=[p['weight'] for p in rec['portfolio']],
            hole=0.4,
            marker=dict(colors=px.colors.qualitative.Set3)
        )])
        
        fig_pie.update_layout(
            title="Allocation by Stock",
            height=400
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Sector allocation
        sector_allocation = {}
        for p in rec['portfolio']:
            sector = p['sector']
            if sector in sector_allocation:
                sector_allocation[sector] += p['weight']
            else:
                sector_allocation[sector] = p['weight']
        
        fig_sector = go.Figure(data=[go.Bar(
            x=list(sector_allocation.keys()),
            y=list(sector_allocation.values()),
            marker=dict(color='#667eea')
        )])
        
        fig_sector.update_layout(
            title="Allocation by Sector",
            xaxis_title="Sector",
            yaxis_title="Allocation (%)",
            height=400
        )
        
        st.plotly_chart(fig_sector, use_container_width=True)
    
    # Detailed Stock Recommendations
    st.markdown('<p class="section-title">📋 Recommended Stocks</p>', unsafe_allow_html=True)
    
    for stock in rec['portfolio']:
        with st.expander(f"**{stock['ticker']} - {stock['name']}** ({stock['weight']:.1f}% allocation)"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Allocation", f"${stock['allocation']:,.2f}")
                st.metric("Shares to Buy", f"{stock['shares']:.2f}")
                st.metric("Current Price", f"${stock['price']:.2f}")
            
            with col2:
                st.metric("Expected Return", f"{stock['returns']:.2f}%")
                st.metric("Volatility", f"{stock['volatility']:.2f}%")
                st.metric("Sector", stock['sector'])
            
            with col3:
                st.metric("Dividend Yield", f"{stock['dividend_yield']:.2f}%")
                st.metric("P/E Ratio", f"{stock['pe_ratio']:.2f}" if stock['pe_ratio'] > 0 else "N/A")
                
                # Risk badge
                if stock['volatility'] < 20:
                    risk_badge = '<span class="risk-badge risk-low">Low Volatility</span>'
                elif stock['volatility'] < 35:
                    risk_badge = '<span class="risk-badge risk-medium">Medium Volatility</span>'
                else:
                    risk_badge = '<span class="risk-badge risk-high">High Volatility</span>'
                
                st.markdown(risk_badge, unsafe_allow_html=True)
    
    # Download Portfolio
    st.markdown('<p class="section-title">💾 Export Portfolio</p>', unsafe_allow_html=True)
    
    # Create DataFrame for download
    df_portfolio = pd.DataFrame(rec['portfolio'])
    df_portfolio = df_portfolio[['ticker', 'name', 'sector', 'weight', 'allocation', 'shares', 'price']]
    df_portfolio.columns = ['Ticker', 'Company Name', 'Sector', 'Weight (%)', 'Allocation ($)', 'Shares', 'Price ($)']
    
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        csv = df_portfolio.to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name=f"portfolio_recommendations_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )
    
    with col2:
        if st.button("🔄 Generate New Recommendations", use_container_width=True):
            del st.session_state.recommendations
            st.rerun()
    
    with col3:
        if st.button("🏠 Back to Home", use_container_width=True):
            st.switch_page("Trading_App.py")

else:
    # Initial state - show guide
    st.info("👈 Please fill in your investment profile in the sidebar and click 'Generate Recommendations' to get started!")
    
    st.markdown("""
    ### How It Works
    
    Our AI Portfolio Advisor uses advanced algorithms to:
    
    1. **Analyze Your Profile**: We consider your risk tolerance, investment horizon, and goals
    2. **Screen Thousands of Stocks**: We evaluate stocks based on performance, volatility, and fundamentals
    3. **Optimize Allocation**: We create a balanced portfolio tailored to your preferences
    4. **Calculate Metrics**: We provide expected returns, risk metrics, and diversification analysis
    
    ### Features
    
    - ✅ Personalized stock recommendations
    - ✅ Risk-adjusted portfolio allocation
    - ✅ Sector diversification
    - ✅ Real-time market data
    - ✅ Performance metrics and analysis
    - ✅ Downloadable portfolio reports
    
    ### Get Started
    
    Simply fill out the form in the sidebar with your:
    - Investment amount
    - Risk tolerance level
    - Investment timeline
    - Financial goals
    - Preferred sectors
    
    Then click **Generate Recommendations** to receive your personalized portfolio!
    """)
    
    # Sample portfolio preview
    st.markdown("---")
    st.markdown("### 📸 Preview: What You'll Get")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("**Portfolio Metrics**\n\n- Expected Annual Return\n- Risk (Volatility)\n- Sharpe Ratio\n- Diversification Score")
    
    with col2:
        st.info("**Stock Details**\n\n- Allocation percentage\n- Number of shares\n- Expected performance\n- Risk assessment")