import streamlit as st
import base64
from pathlib import Path
import datetime
import sqlite3
import hashlib
import pandas as pd
import os
import time
from typing import Tuple, Dict, Optional

# Authentication Manager Class with Login Attempt Limiter
class AuthenticationManager:
    def __init__(self, db_path="users.db"):
        self.db_path = db_path
        self.MAX_ATTEMPTS = 3
        self.LOCKOUT_DURATION = 60  # seconds (1 minute)
        self.init_database()
    
    def init_database(self):
        """Initialize the user database with login attempts tracking"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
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
        
        # New table for tracking login attempts
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS login_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN DEFAULT 0,
                ip_address TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def get_failed_attempts(self, username: str) -> Tuple[int, Optional[datetime.datetime]]:
        """
        Get the number of failed login attempts and the time of last attempt
        Returns: (attempt_count, last_attempt_time)
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get failed attempts in the last 5 minutes
            five_minutes_ago = datetime.datetime.now() - datetime.timedelta(minutes=5)
            
            cursor.execute('''
                SELECT COUNT(*), MAX(attempt_time)
                FROM login_attempts
                WHERE username = ? 
                AND success = 0 
                AND attempt_time > ?
            ''', (username, five_minutes_ago.strftime('%Y-%m-%d %H:%M:%S')))
            
            result = cursor.fetchone()
            conn.close()
            attempt_count = result[0] if result[0] else 0

            # FIX: Better datetime parsing
            if result[1]:
                try:
                    last_attempt = datetime.datetime.strptime(result[1], '%Y-%m-%d %H:%M:%S')
                except:
                    try:
                        last_attempt = datetime.datetime.strptime(result[1].split('.')[0], '%Y-%m-%d %H:%M:%S')
                    except:
                        last_attempt = datetime.datetime.now() - datetime.timedelta(seconds=10)
            else:
                last_attempt = None

            return attempt_count, last_attempt
            
        except Exception as e:
            print(f"Database error: {e}")  # Debug
            return 0, None
    
    def is_account_locked(self, username: str) -> Tuple[bool, Optional[int]]:
        """
        Check if account is locked due to failed attempts
        Returns: (is_locked, seconds_remaining)
        """
        attempt_count, last_attempt = self.get_failed_attempts(username)
        
        if attempt_count >= self.MAX_ATTEMPTS and last_attempt:
            time_since_last_attempt = (datetime.datetime.now() - last_attempt).total_seconds()
            
            if time_since_last_attempt < self.LOCKOUT_DURATION:
                seconds_remaining = int(self.LOCKOUT_DURATION - time_since_last_attempt)
                return True, seconds_remaining
            else:
                # Lockout period has passed, clear old attempts
                self.clear_login_attempts(username)
                return False, None
        
        return False, None
    
    def record_login_attempt(self, username: str, success: bool, ip_address: str = None):
        """Record a login attempt"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO login_attempts (username, success, ip_address)
                VALUES (?, ?, ?)
            ''', (username, success, ip_address))
            
            conn.commit()
            conn.close()
        except Exception as e:
            pass
    
    def clear_login_attempts(self, username: str):
        """Clear login attempts for a user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                DELETE FROM login_attempts
                WHERE username = ?
            ''', (username,))
            
            conn.commit()
            conn.close()
        except Exception as e:
            pass
    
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
    
    def authenticate_user(self, username: str, password: str) -> Tuple[bool, any]:
        """
        Authenticate user login with attempt limiting
        Returns: (success, result/error_message)
        """
        # Check if account is locked
        is_locked, seconds_remaining = self.is_account_locked(username)
        
        if is_locked:
            minutes = seconds_remaining // 60
            seconds = seconds_remaining % 60
            if minutes > 0:
                time_msg = f"{minutes} minute(s) and {seconds} second(s)"
            else:
                time_msg = f"{seconds} second(s)"
            
            return False, f"Account temporarily locked due to multiple failed attempts. Please try again in {time_msg}."
        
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
                # Successful login - clear any previous failed attempts
                self.clear_login_attempts(username)
                self.record_login_attempt(username, success=True)
                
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
                    'user_type': user[4]
                }
                
                conn.close()
                return True, user_data
            else:
                # Failed login - record attempt
                self.record_login_attempt(username, success=False)
                
                # Check how many attempts are left
                attempt_count, _ = self.get_failed_attempts(username)
                attempts_left = self.MAX_ATTEMPTS - attempt_count
                
                conn.close()
                
                if attempts_left > 0:
                    return False, f"Invalid username or password. {attempts_left} attempt(s) remaining before temporary lockout."
                else:
                    return False, f"Invalid username or password. Account locked for {self.LOCKOUT_DURATION} seconds."
                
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

# Initialize session state
if 'user_authenticated' not in st.session_state:
    st.session_state.user_authenticated = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None
if 'auth_manager' not in st.session_state:
    st.session_state.auth_manager = AuthenticationManager()
if 'show_login_page' not in st.session_state:
    st.session_state.show_login_page = False

# Page config
st.set_page_config(
    page_title="Trade Analytics",
    page_icon="📈", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# LOGIN PAGE FUNCTION
def show_login_page():
    """Display login page with fullscreen autoplay background video and countdown timer"""

    # Path to your video file
    video_path = os.path.join(os.getcwd(), "login1.mp4")

    if not os.path.exists(video_path):
        st.error("❌ Video file not found. Make sure 'login1.mp4' is in the same folder.")
        return

    # Read and encode video
    with open(video_path, "rb") as video_file:
        video_bytes = video_file.read()
        video_base64 = base64.b64encode(video_bytes).decode()

    # Inject CSS styling for fullscreen video
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

        * {
            font-family: 'Inter', sans-serif;
            margin: 0;
            padding: 0;
        }

        #MainMenu, footer, header {visibility: hidden;}
        
        .stApp > header {display: none;}
        
        .video-background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: -1;
            overflow: hidden;
        }
        
        .video-background video {
            position: absolute;
            top: 50%;
            left: 50%;
            min-width: 100%;
            min-height: 100%;
            width: auto;
            height: auto;
            transform: translate(-50%, -50%);
            object-fit: cover;
        }

        .overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background: rgba(0, 0, 0, 0.3);
            z-index: 0;
        }

        .login-container {
            z-index: 10;
            max-width: 480px;
            margin: 0 auto;
            padding-top: 2rem;
        }
        
        .login-box {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(15px);
            padding: 3rem 2.5rem;
            border-radius: 24px;
            box-shadow: 0 25px 70px rgba(0, 0, 0, 0.5);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .login-header {
            text-align: center;
            margin-bottom: 2rem;
        }

        .login-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
            animation: float 3s ease-in-out infinite;
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }

        .login-header h1 {
            color: #ffffff;
            font-size: 2.2rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.5);
        }

        .login-header p {
            color: #e0e7ff;
            font-size: 0.95rem;
            font-weight: 500;
            text-shadow: 1px 1px 4px rgba(0, 0, 0, 0.5);
        }

        .stTextInput > div > div > input {
            border-radius: 10px;
            border: 2px solid rgba(255, 255, 255, 0.3);
            padding: 0.75rem;
            font-size: 1rem;
            transition: all 0.3s ease;
            background: rgba(255, 255, 255, 0.1);
            color: white;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: #252A43;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.3);
            background: rgba(255, 255, 255, 0.15);
        }
        
        .stTextInput > label {
            color: white !important;
            font-weight: 600;
        }
        
        .stSelectbox > label {
            color: white !important;
            font-weight: 600;
        }
        
        .stSelectbox > div > div {
            background: rgba(255, 255, 255, 0.1);
            border: 2px solid rgba(255, 255, 255, 0.3);
            color: white;
        }
        
        .stCheckbox > label {
            color: white !important;
        }

        .stButton button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 0.85rem 2rem;
            font-size: 1rem;
            font-weight: 600;
            border-radius: 12px;
            transition: all 0.3s ease;
            width: 100%;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }

        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
        }
        
        .stButton button:active {
            transform: translateY(0px);
        }
        
        .stTabs [data-baseweb="tab-list"] {
            gap: 1rem;
            background: transparent;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            color: white;
        }
        
        .stTabs [aria-selected="true"] {
            background: rgba(102, 126, 234, 0.4);
            color: white;
        }
        
        .stMarkdown, .stMarkdown p, .stMarkdown h3 {
            color: white !important;
        }
        
        a {
            color: #a5b4fc !important;
        }
        
        .stApp {
            background: transparent;
        }
        
        div[data-testid="stToolbar"] {
            display: none;
        }
        </style>
    """, unsafe_allow_html=True)

    # Fullscreen video background
    st.markdown(f"""
        <div class="video-background">
            <video autoplay loop muted playsinline>
                <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
                Your browser does not support the video tag.
            </video>
        </div>
        <div class="overlay"></div>
    """, unsafe_allow_html=True)

    # Login form container
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="login-box">
            <div class="login-header">
                <div class="login-icon">📈</div>
                <h1>Trade Analytics</h1>
                <p>Welcome back! Log in to explore the world of smart stock insights</p>
                <p>Professional Financial Analysis & Stock Prediction Platform</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Create tabs for Login and Register
    st.markdown("<br><br>", unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["🔐 Login", "✨ Create Account"])

# --- LOGIN TAB WITH COUNTDOWN TIMER ---
    # --- LOGIN TAB WITH COUNTDOWN TIMER ---
    with tab1:
        st.markdown("<h3 style='color: white; font-weight: 600;'>Sign In to Your Account</h3>", unsafe_allow_html=True)
        
        username = st.text_input("Username", key="login_username", placeholder="Enter your username")
        
        # Initialize lock status
        is_account_locked = False
        lock_seconds = 0
        
        # CHECK FOR LOCKOUT IMMEDIATELY
        if username:
            is_account_locked, lock_seconds = st.session_state.auth_manager.is_account_locked(username)
        
        # SHOW COUNTDOWN IF LOCKED
        if is_account_locked and lock_seconds:
            minutes = lock_seconds // 60
            seconds = lock_seconds % 60
            
            st.markdown(f"""
                <div style='background: rgba(220, 53, 69, 0.2); 
                            border: 2px solid #dc3545; 
                            border-radius: 12px; 
                            padding: 1.5rem; 
                            text-align: center;
                            margin: 1rem 0;'>
                    <div style='font-size: 3rem; margin-bottom: 0.5rem;'>🔒</div>
                    <h3 style='color: #ff6b6b; margin-bottom: 0.5rem;'>Account Temporarily Locked</h3>
                    <p style='color: white; font-size: 1.1rem; font-weight: 600;'>
                        Please wait <span style='color: #ff6b6b; font-size: 1.8rem;'>{minutes}:{seconds:02d}</span>
                    </p>
                    <p style='color: #e0e7ff; font-size: 0.9rem; margin-top: 0.5rem;'>
                        Too many failed login attempts. Try again after timer expires.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            progress = 1 - (lock_seconds / 60)
            st.progress(progress, text=f"⏳ Unlocking in {lock_seconds} seconds...")
            
            # Auto refresh
            time.sleep(1)
            st.rerun()
        
        # Show password field only if not locked
        password = st.text_input("Password", type="password", key="login_password", 
                                placeholder="Enter your password", 
                                disabled=is_account_locked)
        
        col1, col2 = st.columns([3, 1])
        with col1:
            remember_me = st.checkbox("Remember me", disabled=is_account_locked)
        with col2:
            st.markdown("<div style='text-align: right;'><a href='#' style='color: #a5b4fc; text-decoration: none; font-size: 0.9rem;'>Forgot?</a></div>", unsafe_allow_html=True)
        
        # LOGIN BUTTON - DISABLED IF LOCKED
        if st.button("🚀 Login", use_container_width=True, key="login_btn", disabled=is_account_locked):
            if username and password:
                success, result = st.session_state.auth_manager.authenticate_user(username, password)
                if success:
                    st.session_state.user_authenticated = True
                    st.session_state.user_data = result
                    st.session_state.show_login_page = False
                    st.success(f"✅ Welcome back, {result['full_name']}!")
                    st.rerun()
                else:
                    st.error(f"❌ {result}")
                    # Force rerun to show countdown if now locked
                    time.sleep(0.3)
                    st.rerun()
            else:
                st.error("⚠️ Please enter both username and password")
    
    # --- CREATE ACCOUNT TAB ---
    with tab2:
        st.markdown("### Create Your Account")
        new_username = st.text_input("Username*", key="reg_username", placeholder="Choose a username")
        new_email = st.text_input("Email*", key="reg_email", placeholder="your.email@example.com")
        new_fullname = st.text_input("Full Name*", key="reg_fullname", placeholder="John Doe")
        new_password = st.text_input("Password*", type="password", key="reg_password", placeholder="Create a strong password")
        confirm_password = st.text_input("Confirm Password*", type="password", key="reg_confirm", placeholder="Re-enter your password")
        
        user_type = st.selectbox("Account Type", ["individual", "institutional", "professional"])
        
        terms = st.checkbox("I agree to the Terms of Service and Privacy Policy")
        
        if st.button("✨ Create Account", use_container_width=True, key="register_btn"):
            if not all([new_username, new_email, new_fullname, new_password, confirm_password]):
                st.error("⚠️ Please fill in all required fields")
            elif new_password != confirm_password:
                st.error("⚠️ Passwords do not match")
            elif len(new_password) < 6:
                st.error("⚠️ Password must be at least 6 characters long")
            elif not terms:
                st.error("⚠️ Please accept the Terms of Service")
            else:
                success, message = st.session_state.auth_manager.create_user(
                    new_username, new_email, new_password, new_fullname, user_type
                )
                if success:
                    st.success(f"✅ {message} Please login to continue.")
                else:
                    st.error(f"❌ {message}")

    st.markdown('</div>', unsafe_allow_html=True)
    
    # Back button
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("← Back to Home", use_container_width=True, key="back_home"):
            st.session_state.show_login_page = False
            st.rerun()

# MAIN TRADING PAGE
def show_trading_page():
    """Display main trading platform page"""
    
    # Enhanced CSS
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            font-family: 'Inter', sans-serif;
        }
        
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        .stApp {
            background: linear-gradient(135deg, #346E87 0%, #21657B 30%, #9A9D9F 100%);
        }
        
        .market-status {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .market-open {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .market-closed {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .pulse {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #28a745;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        .user-profile {
            display: inline-flex;
            align-items: center;
            gap: 0.75rem;
            background: white;
            padding: 0.5rem 1rem;
            border-radius: 25px;
            border: 2px solid #e0e7ff;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            margin-left: 1rem;
        }
        
        .user-avatar {
            width: 35px;
            height: 35px;
            border-radius: 50%;
            background: linear-gradient(135deg, #7986cb, #5c6bc0);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .news-ticker-container {
            background: #1a365d;
            color: white;
            padding: 0.75rem;
            border-radius: 8px;
            overflow: hidden;
            margin: 1rem 0;
        }
        
        .news-ticker {
            display: flex;
            white-space: nowrap;
            animation: scroll 30s linear infinite;
        }
        
        @keyframes scroll {
            0% { transform: translateX(100%); }
            100% { transform: translateX(-100%); }
        }
        
        .news-item {
            margin-right: 3rem;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .tool-container {
            background: #F9F1FF;
            padding: 2rem;
            border-radius: 12px;
            margin: 1rem 0;
            border: 1px solid #e0e7ff;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            transition: all 0.3s ease;
        }
        
        .tool-container:hover {
           box-shadow: 0 6px 16px rgba(33, 101, 123, 0.3);
        }
        
        .tool-title {
            color: #1a365d;
            font-size: 1.4rem;
            font-weight: 700;
            margin-bottom: 1rem;
        }
        
        .tool-desc {
            color: #5a6c7d;
            font-size: 0.95rem;
            line-height: 1.6;
        }
        
        .video-container {
            position: relative;
            width: 100%;
            height: 450px;
            overflow: hidden;
            border-radius: 20px;
            margin-bottom: 2rem;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3);
        }
        
        .video-container video {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        .video-text {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: white;
            text-align: center;
            background: rgba(0, 0, 0, 0.5);
            backdrop-filter: blur(10px);
            padding: 2rem 3rem;
            border-radius: 20px;
            border: 2px solid rgba(255, 255, 255, 0.2);
        }
        
        .video-text h1 {
            margin: 0;
            font-size: 3.5rem;
            font-weight: 800;
            text-shadow: 2px 2px 10px rgba(0, 0, 0, 0.5);
        }
        
        .video-text p {
            margin: 0.5rem 0 0 0;
            font-size: 1.3rem;
            opacity: 0.95;
        }
        
        .cta-section {
            background: linear-gradient(135deg, #7986cb 0%, #5c6bc0 100%);
            color: white;
            padding: 3rem 2rem;
            border-radius: 12px;
            text-align: center;
            margin: 2rem 0;
            box-shadow: 0 8px 20px rgba(121, 134, 203, 0.3);
        }
        
        .cta-section h2 {
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }
        
        .cta-section p {
            font-size: 1.1rem;
            margin-bottom: 1.5rem;
            opacity: 0.95;
        }
        
        .footer {
            text-align: center;
            padding: 2rem 1rem;
            border-top: 1px solid #e0e7ff;
            color: #7986cb;
            font-size: 0.9rem;
            margin-top: 3rem;
        }
        
        .education-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 12px;
            margin: 1rem 0;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }
        
        .education-card h3 {
            font-size: 1.5rem;
            margin-bottom: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    # Helper function for market status
    def get_market_status():
        now = datetime.datetime.now()
        is_weekday = now.weekday() < 5
        market_open = datetime.time(9, 30)
        market_close = datetime.time(16, 0)
        is_market_hours = market_open <= now.time() <= market_close
        
        if is_weekday and is_market_hours:
            return "open"
        return "closed"

    # Header with user info
    col1, col2, col3 = st.columns([2, 2, 1])

    with col2:
        market_status = get_market_status()
        status_class = "market-open" if market_status == "open" else "market-closed"
        status_text = "Market Open" if market_status == "open" else "Market Closed"
        
        st.markdown(f"""
            <div class="market-status {status_class}">
                <div class="pulse"></div>
                {status_text}
            </div>
        """, unsafe_allow_html=True)

    with col3:
        if st.session_state.user_authenticated:
            user = st.session_state.user_data
            initials = ''.join([word[0].upper() for word in user['full_name'].split()[:2]])
            
            st.markdown(f"""
                <div class="user-profile">
                    <div class="user-avatar">{initials}</div>
                    <span style="color: #1a365d; font-weight: 600;">{user['full_name']}</span>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚪 Logout", key="logout_btn"):
                st.session_state.user_authenticated = False
                st.session_state.user_data = None
                st.success("Logged out successfully!")
                st.rerun()
        else:
            if st.button("🔐 Sign In / Register", key="show_login_btn"):
                st.session_state.show_login_page = True
                st.rerun()

    # News Ticker
    st.markdown("""
        <div class="news-ticker-container">
            <div class="news-ticker">
                <span class="news-item">📊 S&P 500 up 0.5% today</span>
                <span class="news-item">💰 AAPL reaches new all-time high</span>
                <span class="news-item">🚀 TSLA announces new production facility</span>
                <span class="news-item">📈 Tech sector leads market gains</span>
                <span class="news-item">📉 Fed maintains interest rates</span>
                <span class="news-item">⚡ NVDA stock splits 10-for-1</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Video Header
    video_file = "tad.mp4"

    try:
        with open(video_file, "rb") as f:
            video_bytes = f.read()
            video_base64 = base64.b64encode(video_bytes).decode()
        
        st.markdown(f"""
            <div class="video-container">
                <video autoplay loop muted playsinline>
                    <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
                </video>
                <div class="video-text">
                    <h1>Trade Analytics</h1>
                    <p>Professional Financial Analysis & Stock Prediction Platform</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    except:
        st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        padding: 4rem 2rem; border-radius: 20px; text-align: center; 
                        color: white; margin-bottom: 2rem; box-shadow: 0 20px 50px rgba(0,0,0,0.3);">
                <h1 style="font-size: 3.5rem; margin-bottom: 1rem; font-weight: 800;">TradeAnalytics Pro</h1>
                <p style="font-size: 1.3rem; opacity: 0.95;">Professional Financial Analysis & Stock Prediction Platform</p>
            </div>
        """, unsafe_allow_html=True)

    # Hero Section
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
            <div style="padding: 1rem;">
                <h2 style="color: #1a365d; font-size: 2rem; margin-bottom: 1rem;">Analyze & Predict with Confidence</h2>
                <p style="color: #EEF8F7; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem;">
                    Make smarter investment decisions with advanced analytics, AI-powered price predictions, and comprehensive portfolio analysis.
                </p>
                <ul style="color: #EEF8F7; margin-left: 1.5rem;">
                    <li style="margin-bottom: 0.75rem;">📊 Real-time stock analysis</li>
                    <li style="margin-bottom: 0.75rem;">🔮 30-day price predictions</li>
                    <li style="margin-bottom: 0.75rem;">📈 CAPM portfolio analysis</li>
                    <li style="margin-bottom: 0.75rem;">🎯 Risk metrics & beta calculations</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        try:
            st.image("image/app.jpeg", use_container_width=True)
        except:
            st.info("📊 Trading Analytics Dashboard Preview")

    st.markdown("---")

    # Analysis Tools Section
    st.markdown('<h2 style="text-align: center; color: #1a365d; margin: 2rem 0;">Analysis Tools</h2>', unsafe_allow_html=True)

    is_authenticated = st.session_state.user_authenticated

    tool_cols = st.columns(2)

    with tool_cols[0]:
        st.markdown("""
            <div class="tool-container">
                <div class="tool-title">📈 Stock Analysis</div>
                <div class="tool-desc">
                    Get detailed technical analysis including price history, P/E ratios, market cap, and more.
                </div>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open Stock Analysis", key="btn_stock", use_container_width=True, disabled=not is_authenticated):
            if is_authenticated:
                st.switch_page("pages/Stock_Analysis.py")

    with tool_cols[1]:
        st.markdown("""
            <div class="tool-container">
                <div class="tool-title">🔮 Price Prediction</div>
                <div class="tool-desc">
                    Explore AI-powered 30-day closing price forecasts using advanced machine learning models.
                </div>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open Prediction", key="btn_predict", use_container_width=True, disabled=not is_authenticated):
            if is_authenticated:
                st.switch_page("pages/Stock_Predication.py")

    with tool_cols[0]:
        st.markdown("""
            <div class="tool-container">
                <div class="tool-title">📊 CAPM Analysis</div>
                <div class="tool-desc">
                    Calculate expected returns using the Capital Asset Pricing Model.
                </div>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open CAPM", key="btn_capm", use_container_width=True, disabled=not is_authenticated):
            if is_authenticated:
                st.switch_page("pages/CAPM_Return.py")

    if not is_authenticated:
        st.info("🔒 Please sign in to access all analysis tools")

    st.markdown("---")

    # CTA Section
    st.markdown("""
        <div class="cta-section">
            <h2>🚀 Ready to Start Trading?</h2>
            <p>Access all premium analysis tools and real-time market data</p>
            <div style="display: flex; gap: 1rem; justify-content: center; align-items: center; flex-wrap: wrap;">
                <span style="font-size: 0.9rem;">✓ Free 14-day trial</span>
                <span style="font-size: 0.9rem;">✓ No credit card required</span>
                <span style="font-size: 0.9rem;">✓ Cancel anytime</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    if not st.session_state.user_authenticated:
        btn_cols = st.columns([1, 2, 1])
        with btn_cols[1]:
            if st.button("🔐 Sign In / Create Account", key="btn_login_cta", use_container_width=True):
                st.session_state.show_login_page = True
                st.rerun()

    st.markdown("---")

    # Educational Resources
    st.markdown('<h2 style="text-align: center; color: #1a365d; margin: 2rem 0;">📚 Learning Center</h2>', unsafe_allow_html=True)

    edu_cols = st.columns(3)

    education_content = [
        {
            "title": "Stock Market Basics",
            "desc": "Learn fundamental concepts of stock trading and investment strategies",
            "icon": "📖",
            "page": "pages/Stock_Market_Basics.py"
        },
        {
            "title": "Technical Analysis 101",
            "desc": "Master chart patterns, indicators, and technical trading signals",
            "icon": "📊",
            "page": "pages/Technical_Analysis_101.py"
        },
        {
            "title": "Portfolio Management",
            "desc": "Understand diversification, risk management, and asset allocation",
            "icon": "💼",
            "page": "pages/AI_Portfolio_Advisor.py"
        }
    ]

    for col, content in zip(edu_cols, education_content):
        with col:
            st.markdown(f"""
                <div class="education-card">
                    <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">{content['icon']}</div>
                    <h3>{content['title']}</h3>
                    <p>{content['desc']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Start Learning {content['icon']}", key=f"learn_{content['title']}", use_container_width=True):
                st.switch_page(content['page'])

    st.markdown("---")

    # Function to convert image to base64
    def get_base64_image(image_path):
        try:
            with open(image_path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        except:
            return None

    # Company list (logos + Wikipedia links)
    companies = [
        {"name": "Apple", "image": "image/apple.png", "link": "https://en.wikipedia.org/wiki/Apple_Inc."},
        {"name": "Microsoft", "image": "image/micro.png", "link": "https://en.wikipedia.org/wiki/Microsoft"},
        {"name": "Google", "image": "image/google.png", "link": "https://en.wikipedia.org/wiki/Google"},
        {"name": "Amazon", "image": "image/amzn.png", "link": "https://en.wikipedia.org/wiki/Amazon_(company)"},
        {"name": "Tesla", "image": "image/Tesla.png", "link": "https://en.wikipedia.org/wiki/Tesla,_Inc."},
        {"name": "Meta", "image": "image/met.png", "link": "https://en.wikipedia.org/wiki/Meta_Platforms"},
        {"name": "NVIDIA", "image": "image/nvda.png", "link": "https://en.wikipedia.org/wiki/Nvidia"},
        {"name": "JPMorgan", "image": "image/jp.png", "link": "https://en.wikipedia.org/wiki/JPMorgan_Chase"},
    ]

    # Page title
    st.markdown("<h2 style='text-align:center; color:#1a365d;'>🏢 Featured Companies</h2>", unsafe_allow_html=True)

    # Display logos in a grid (4 per row)
    cols = st.columns(4)

    for i, company in enumerate(companies):
        with cols[i % 4]:
            img_path = Path(company["image"])
            if img_path.exists():
                img_base64 = get_base64_image(img_path)
                if img_base64:
                    st.markdown(
                        f"""
                        <a href="{company['link']}" target="_blank">
                            <img src="data:image/png;base64,{img_base64}" width="100" style="margin:10px; border-radius:10px; transition:0.3s;">
                        </a>
                        """,
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    f"<a href='{company['link']}' target='_blank'>📦 {company['name']}</a>",
                    unsafe_allow_html=True,
                )

    st.markdown("---")

    # Footer
    st.markdown("""
        <div class="footer">
            <p style="font-size: 1rem; font-weight: 600; margin-bottom: 1rem;">TradeAnalytics Pro</p>
            <div style="display: flex; justify-content: center; gap: 2rem; margin: 1rem 0; flex-wrap: wrap;">
                <a href="#" style="color: #EEF8F7; text-decoration: none;">About Us</a>
                <a href="#" style="color: #EEF8F7; text-decoration: none;">Contact</a>
                <a href="#" style="color: #EEF8F7; text-decoration: none;">Privacy Policy</a>
                <a href="#" style="color: #EEF8F7; text-decoration: none;">Terms of Service</a>
                <a href="#" style="color: #EEF8F7; text-decoration: none;">API Documentation</a>
            </div>
            <div style="margin-top: 1.5rem; display: flex; justify-content: center; gap: 1.5rem;">
                <a href="#" style="color: #EEF8F7; font-size: 1.5rem; text-decoration: none;">📘</a>
                <a href="#" style="color: #EEF8F7; font-size: 1.5rem; text-decoration: none;">🦅</a>
                <a href="#" style="color: #EEF8F7; font-size: 1.5rem; text-decoration: none;">💼</a>
                <a href="#" style="color: #EEF8F7; font-size: 1.5rem; text-decoration: none;">📸</a>
            </div>
            <p style="margin-top: 1.5rem;">© 2025 TradeAnalytics Pro. All rights reserved.</p>
            <p style="margin-top: 0.5rem; font-size: 0.85rem;">
                <strong>Disclaimer:</strong> For educational purposes only. Not financial advice. 
                Past performance does not guarantee future results.
            </p>
            <p style="margin-top: 0.5rem; font-size: 0.8rem; color: #9fa8da;">
                Made with ❤️ for traders worldwide
            </p>
        </div>
    """, unsafe_allow_html=True)

# MAIN APPLICATION LOGIC
def main():
    """Main application controller"""
    
    # Route to appropriate page based on authentication state
    if st.session_state.show_login_page:
        show_login_page()
    else:
        show_trading_page()

if __name__ == "__main__":
    main()