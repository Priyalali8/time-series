# auth.py - Authentication System
import streamlit as st
import hashlib
import sqlite3
import datetime
import pandas as pd
from pathlib import Path

class AuthenticationManager:
    def __init__(self, db_path="users.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the user database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP,
                is_active BOOLEAN DEFAULT 1,
                user_type TEXT DEFAULT 'individual'
            )
        ''')
        
        # Create user portfolios table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_portfolios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                portfolio_name TEXT NOT NULL,
                stocks TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Create user preferences table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                theme TEXT DEFAULT 'default',
                default_timeframe TEXT DEFAULT '1y',
                favorite_stocks TEXT,
                risk_tolerance TEXT DEFAULT 'moderate',
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Create analysis history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                analysis_type TEXT NOT NULL,
                ticker TEXT,
                parameters TEXT,
                results TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def create_user(self, username, email, password, full_name, user_type='individual'):
        """Create a new user account"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            password_hash = self.hash_password(password)
            
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, full_name, user_type)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, email, password_hash, full_name, user_type))
            
            user_id = cursor.lastrowid
            
            # Create default preferences
            cursor.execute('''
                INSERT INTO user_preferences (user_id)
                VALUES (?)
            ''', (user_id,))
            
            conn.commit()
            conn.close()
            return True, "Account created successfully!"
            
        except sqlite3.IntegrityError as e:
            if "username" in str(e):
                return False, "Username already exists"
            elif "email" in str(e):
                return False, "Email already exists"
            else:
                return False, "Registration failed"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def authenticate_user(self, username, password):
        """Authenticate user login"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            password_hash = self.hash_password(password)
            
            cursor.execute('''
                SELECT id, username, email, full_name, user_type, is_active
                FROM users 
                WHERE username = ? AND password_hash = ? AND is_active = 1
            ''', (username, password_hash))
            
            user = cursor.fetchone()
            
            if user:
                # Update last login
                cursor.execute('''
                    UPDATE users SET last_login = CURRENT_TIMESTAMP
                    WHERE id = ?
                ''', (user[0],))
                conn.commit()
                
                user_data = {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2],
                    'full_name': user[3],
                    'user_type': user[4],
                    'is_active': user[5]
                }
                
                conn.close()
                return True, user_data
            else:
                conn.close()
                return False, "Invalid username or password"
                
        except Exception as e:
            return False, f"Authentication error: {str(e)}"
    
    def get_user_preferences(self, user_id):
        """Get user preferences"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT theme, default_timeframe, favorite_stocks, risk_tolerance
                FROM user_preferences
                WHERE user_id = ?
            ''', (user_id,))
            
            prefs = cursor.fetchone()
            conn.close()
            
            if prefs:
                return {
                    'theme': prefs[0],
                    'default_timeframe': prefs[1],
                    'favorite_stocks': prefs[2] or '',
                    'risk_tolerance': prefs[3]
                }
            else:
                return {
                    'theme': 'default',
                    'default_timeframe': '1y',
                    'favorite_stocks': '',
                    'risk_tolerance': 'moderate'
                }
        except Exception:
            return {
                'theme': 'default',
                'default_timeframe': '1y',
                'favorite_stocks': '',
                'risk_tolerance': 'moderate'
            }
    
    def save_analysis_history(self, user_id, analysis_type, ticker, parameters, results):
        """Save analysis to user's history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO analysis_history (user_id, analysis_type, ticker, parameters, results)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, analysis_type, ticker, str(parameters), str(results)))
            
            conn.commit()
            conn.close()
            return True
        except Exception:
            return False
    
    def get_user_analysis_history(self, user_id, limit=10):
        """Get user's recent analysis history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT analysis_type, ticker, created_at
                FROM analysis_history
                WHERE user_id = ?
                ORDER BY created_at DESC
                LIMIT ?
            ''', (user_id, limit))
            
            history = cursor.fetchall()
            conn.close()
            
            return [{'type': h[0], 'ticker': h[1], 'date': h[2]} for h in history]
        except Exception:
            return []

# login_page.py - Login Interface
def show_login_page():
    st.set_page_config(
        page_title="Time Series - Login",
        page_icon="🔐",
        layout="centered"
    )
    
    # Initialize auth manager
    if 'auth_manager' not in st.session_state:
        st.session_state.auth_manager = AuthenticationManager()
    
    st.title("Time Series Analytics Platform")
    st.markdown("### Financial Analysis & Forecasting System")
    
    # Create tabs for Login and Register
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login to Your Account")
        
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit_login = st.form_submit_button("Login")
            
            if submit_login:
                if username and password:
                    success, result = st.session_state.auth_manager.authenticate_user(username, password)
                    if success:
                        st.session_state.user_authenticated = True
                        st.session_state.user_data = result
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error(result)
                else:
                    st.error("Please enter both username and password")
    
    with tab2:
        st.subheader("Create New Account")
        
        with st.form("register_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                reg_username = st.text_input("Username*")
                reg_email = st.text_input("Email*")
                reg_full_name = st.text_input("Full Name*")
            
            with col2:
                reg_password = st.text_input("Password*", type="password")
                reg_confirm_password = st.text_input("Confirm Password*", type="password")
                user_type = st.selectbox("Account Type", 
                                       ["individual", "professional", "institutional"])
            
            st.markdown("*Required fields")
            
            submit_register = st.form_submit_button("Create Account")
            
            if submit_register:
                if all([reg_username, reg_email, reg_password, reg_full_name]):
                    if reg_password == reg_confirm_password:
                        if len(reg_password) >= 6:
                            success, message = st.session_state.auth_manager.create_user(
                                reg_username, reg_email, reg_password, reg_full_name, user_type
                            )
                            if success:
                                st.success(message)
                                st.info("Please login with your new account")
                            else:
                                st.error(message)
                        else:
                            st.error("Password must be at least 6 characters long")
                    else:
                        st.error("Passwords do not match")
                else:
                    st.error("Please fill in all required fields")

# dashboard.py - User Dashboard
def show_dashboard():
    st.set_page_config(
        page_title="Time Series - Dashboard",
        page_icon="📊",
        layout="wide"
    )
    
    # Check authentication
    if not st.session_state.get('user_authenticated', False):
        st.error("Please login to access the dashboard")
        st.stop()
    
    user_data = st.session_state.user_data
    
    # Sidebar with user info and navigation
    with st.sidebar:
        st.markdown(f"## Welcome, {user_data['full_name']}")
        st.markdown(f"**Account Type:** {user_data['user_type'].title()}")
        st.markdown("---")
        
        # Quick Actions
        st.markdown("### Quick Actions")
        if st.button("🔍 Stock Analysis", use_container_width=True):
            st.switch_page("pages/1_Stock_Analysis.py")
        if st.button("📈 Price Prediction", use_container_width=True):
            st.switch_page("pages/2_Stock_Prediction.py")
        if st.button("💹 CAPM Analysis", use_container_width=True):
            st.switch_page("pages/3_CAPM_Return.py")
        
        st.markdown("---")
        
        # User Settings
        if st.button("⚙️ Settings"):
            st.session_state.show_settings = True
        
        if st.button("🚪 Logout"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    # Main Dashboard Content
    st.title("Time Series Analytics Dashboard")
    st.markdown(f"Welcome back, **{user_data['full_name']}**!")
    
    # Dashboard Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    # Get user preferences and history
    auth_manager = AuthenticationManager()
    preferences = auth_manager.get_user_preferences(user_data['id'])
    history = auth_manager.get_user_analysis_history(user_data['id'])
    
    with col1:
        st.metric("Total Analyses", len(history))
    
    with col2:
        st.metric("Account Type", user_data['user_type'].title())
    
    with col3:
        st.metric("Risk Tolerance", preferences['risk_tolerance'].title())
    
    with col4:
        st.metric("Default Timeframe", preferences['default_timeframe'].upper())
    
    st.markdown("---")
    
    # Recent Activity Section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Recent Analysis History")
        if history:
            history_df = pd.DataFrame(history)
            history_df['date'] = pd.to_datetime(history_df['date'])
            history_df['date'] = history_df['date'].dt.strftime('%Y-%m-%d %H:%M')
            
            st.dataframe(
                history_df[['type', 'ticker', 'date']].rename(columns={
                    'type': 'Analysis Type',
                    'ticker': 'Symbol',
                    'date': 'Date'
                }),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No analysis history yet. Start by analyzing some stocks!")
    
    with col2:
        st.subheader("Quick Stats")
        
        if history:
            analysis_types = pd.Series([h['type'] for h in history]).value_counts()
            st.write("**Most Used Analysis:**")
            for analysis_type, count in analysis_types.head(3).items():
                st.write(f"• {analysis_type}: {count}")
        
        st.markdown("**Favorite Stocks:**")
        fav_stocks = preferences['favorite_stocks']
        if fav_stocks:
            for stock in fav_stocks.split(',')[:5]:
                st.write(f"• {stock.strip()}")
        else:
            st.write("No favorites set")
    
    # Market Overview Section
    st.markdown("---")
    st.subheader("Market Overview")
    
    # You can add market data here
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**S&P 500**\nReal-time market data integration available in analysis modules")
    
    with col2:
        st.info("**NASDAQ**\nTechnical analysis tools ready for use")
    
    with col3:
        st.info("**Portfolio Analysis**\nCAPM tools available for risk assessment")
    
    # Settings Modal
    if st.session_state.get('show_settings', False):
        show_settings_modal(auth_manager, user_data['id'], preferences)

def show_settings_modal(auth_manager, user_id, current_prefs):
    """Show user settings in a modal-like container"""
    st.markdown("---")
    st.subheader("⚙️ User Settings")
    
    with st.form("settings_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            theme = st.selectbox("Theme", ["default", "dark", "light"], 
                               index=["default", "dark", "light"].index(current_prefs['theme']))
            
            default_timeframe = st.selectbox("Default Timeframe", 
                                           ["5d", "1mo", "6mo", "1y", "5y", "max"],
                                           index=["5d", "1mo", "6mo", "1y", "5y", "max"].index(current_prefs['default_timeframe']))
        
        with col2:
            risk_tolerance = st.selectbox("Risk Tolerance", 
                                        ["conservative", "moderate", "aggressive"],
                                        index=["conservative", "moderate", "aggressive"].index(current_prefs['risk_tolerance']))
            
            favorite_stocks = st.text_input("Favorite Stocks (comma separated)", 
                                           value=current_prefs['favorite_stocks'])
        
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.form_submit_button("Save Settings", use_container_width=True):
                # Update preferences in database
                try:
                    conn = sqlite3.connect(auth_manager.db_path)
                    cursor = conn.cursor()
                    
                    cursor.execute('''
                        UPDATE user_preferences 
                        SET theme = ?, default_timeframe = ?, favorite_stocks = ?, risk_tolerance = ?
                        WHERE user_id = ?
                    ''', (theme, default_timeframe, favorite_stocks, risk_tolerance, user_id))
                    
                    conn.commit()
                    conn.close()
                    
                    st.success("Settings saved successfully!")
                    st.session_state.show_settings = False
                    st.rerun()
                except Exception as e:
                    st.error(f"Error saving settings: {str(e)}")
        
        with col2:
            if st.form_submit_button("Cancel", use_container_width=True):
                st.session_state.show_settings = False
                st.rerun()

# main_app.py - Updated main application with authentication
def main():
    # Initialize session state
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    
    # Show appropriate page based on authentication status
    if not st.session_state.user_authenticated:
        show_login_page()
    else:
        show_dashboard()

if __name__ == "__main__":
    main()