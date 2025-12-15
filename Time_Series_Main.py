import streamlit as st
from auth import AuthenticationManager, show_login_page, show_dashboard
import sqlite3

# Page configuration
st.set_page_config(
    page_title="Time Series Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize authentication manager
if 'auth_manager' not in st.session_state:
    st.session_state.auth_manager = AuthenticationManager()

# Check authentication status
def check_authentication():
    """Check if user is authenticated"""
    return st.session_state.get('user_authenticated', False)

# Main application logic
def main():
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .welcome-text {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: linear-gradient(145deg, #f0f0f0, #ffffff);
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-container {
        background: linear-gradient(145deg, #e6f3ff, #cce7ff);
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa, #e9ecef);
    }
    </style>
    """, unsafe_allow_html=True)

    # Check if user is authenticated
    if not check_authentication():
        show_login_page()
    else:
        show_dashboard()

# Enhanced Stock Analysis page with user tracking
def enhanced_stock_analysis():
    """Enhanced stock analysis with user session tracking"""
    if not check_authentication():
        st.error("Please login to access this feature")
        return
    
    user_data = st.session_state.user_data
    auth_manager = st.session_state.auth_manager
    
    st.title("Stock Analysis - Technical Analysis Suite")
    st.markdown(f"*Analyzing for: {user_data['full_name']}*")
    
    # Your existing stock analysis code here, but with added user tracking
    ticker = st.text_input("Stock Ticker", "TSLA")
    
    if st.button("Analyze Stock"):
        # Save analysis to user history
        parameters = {"ticker": ticker, "analysis_type": "technical"}
        results = {"status": "completed", "timestamp": str(st.datetime.now())}
        
        auth_manager.save_analysis_history(
            user_data['id'], 
            "Stock Analysis", 
            ticker, 
            parameters, 
            results
        )
        
        st.success(f"Analysis for {ticker} completed and saved to your history!")

# User preferences integration
def get_user_default_settings():
    """Get user's default settings for analysis"""
    if check_authentication():
        auth_manager = st.session_state.auth_manager
        user_data = st.session_state.user_data
        return auth_manager.get_user_preferences(user_data['id'])
    return {
        'theme': 'default',
        'default_timeframe': '1y',
        'favorite_stocks': '',
        'risk_tolerance': 'moderate'
    }

# Enhanced sidebar with user info
def show_authenticated_sidebar():
    """Show sidebar for authenticated users"""
    if check_authentication():
        user_data = st.session_state.user_data
        preferences = get_user_default_settings()
        
        with st.sidebar:
            st.markdown("---")
            st.markdown(f"### 👤 {user_data['full_name']}")
            st.markdown(f"**Type:** {user_data['user_type'].title()}")
            st.markdown(f"**Risk Profile:** {preferences['risk_tolerance'].title()}")
            
            if preferences['favorite_stocks']:
                st.markdown("**Favorites:**")
                for stock in preferences['favorite_stocks'].split(',')[:3]:
                    st.markdown(f"• {stock.strip()}")
            
            st.markdown("---")
            
            if st.button("📊 Dashboard"):
                st.switch_page("Time_Series_Main.py")
            
            if st.button("🚪 Logout"):
                # Clear session state
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()

# Update existing pages to include authentication
def update_existing_pages():
    """Instructions for updating existing pages"""
    return """
    To integrate authentication with your existing pages, add this to the top of each page:
    
    # At the top of each page (Stock_Analysis.py, Stock_Prediction.py, etc.)
    import sys
    sys.path.append('.')
    from Time_Series_Main import check_authentication, show_authenticated_sidebar, get_user_default_settings
    
    # At the beginning of each page's main function
    if not check_authentication():
        st.error("Please login to access this feature")
        st.stop()
    
    show_authenticated_sidebar()
    
    # Use user preferences for default values
    user_prefs = get_user_default_settings()
    default_timeframe = user_prefs['default_timeframe']
    """

# Database utilities for portfolio management
class PortfolioManager:
    def __init__(self, auth_manager):
        self.auth_manager = auth_manager
    
    def save_portfolio(self, user_id, portfolio_name, stocks):
        """Save user portfolio"""
        try:
            conn = sqlite3.connect(self.auth_manager.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO user_portfolios (user_id, portfolio_name, stocks)
                VALUES (?, ?, ?)
            ''', (user_id, portfolio_name, ','.join(stocks)))
            
            conn.commit()
            conn.close()
            return True
        except Exception:
            return False
    
    def get_user_portfolios(self, user_id):
        """Get user's saved portfolios"""
        try:
            conn = sqlite3.connect(self.auth_manager.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT portfolio_name, stocks, created_at
                FROM user_portfolios
                WHERE user_id = ?
                ORDER BY created_at DESC
            ''', (user_id,))
            
            portfolios = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'name': p[0], 
                    'stocks': p[1].split(','), 
                    'created': p[2]
                } for p in portfolios
            ]
        except Exception:
            return []

# Enhanced CAPM analysis with portfolio saving
def enhanced_capm_analysis():
    """Enhanced CAPM analysis with portfolio saving functionality"""
    if not check_authentication():
        st.error("Please login to access this feature")
        return
    
    user_data = st.session_state.user_data
    portfolio_manager = PortfolioManager(st.session_state.auth_manager)
    
    st.title("CAPM Portfolio Analysis")
    
    # Load saved portfolios
    saved_portfolios = portfolio_manager.get_user_portfolios(user_data['id'])
    
    if saved_portfolios:
        st.subheader("Your Saved Portfolios")
        portfolio_names = [p['name'] for p in saved_portfolios]
        selected_portfolio = st.selectbox("Load Portfolio", ["New Analysis"] + portfolio_names)
        
        if selected_portfolio != "New Analysis":
            portfolio_data = next(p for p in saved_portfolios if p['name'] == selected_portfolio)
            st.info(f"Loaded portfolio: {', '.join(portfolio_data['stocks'])}")
    
    # Your existing CAPM analysis code here
    stocks_list = st.multiselect(
        "Choose up to 4 stocks",
        ("AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "JPM"),
        ["AAPL", "TSLA"]
    )
    
    # Save portfolio functionality
    if stocks_list:
        col1, col2 = st.columns([3, 1])
        with col2:
            portfolio_name = st.text_input("Portfolio Name")
            if st.button("Save Portfolio") and portfolio_name:
                if portfolio_manager.save_portfolio(user_data['id'], portfolio_name, stocks_list):
                    st.success("Portfolio saved!")
                else:
                    st.error("Failed to save portfolio")

if __name__ == "__main__":
    main()
