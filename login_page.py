import streamlit as st
import base64
from pathlib import Path
from auth import AuthenticationManager

# Page Configuration
st.set_page_config(
    page_title="TradeAnalytics Pro - Login",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize Authentication Manager
if 'auth_manager' not in st.session_state:
    st.session_state.auth_manager = AuthenticationManager()

# Initialize session state
if 'user_authenticated' not in st.session_state:
    st.session_state.user_authenticated = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None

# Enhanced CSS Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Login container */
    .login-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 2rem;
    }
    
    /* Glass morphism card */
    .glass-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 3rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Logo section */
    .logo-section {
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .logo-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .logo-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .logo-subtitle {
        color: #EEF2F6;
        font-size: 1.1rem;
        font-weight: 400;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background: transparent;
        border-bottom: 2px solid #e0e7ff;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        padding: 0 2rem;
        background: transparent;
        border-radius: 8px 8px 0 0;
        color: #FBFEFF;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white !important;
    }
    
    /* Form styling */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e0e7ff;
        padding: 1rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stSelectbox > div > div > select {
        border-radius: 12px;
        border: 2px solid #e0e7ff;
        padding: 1rem;
        font-size: 1rem;
    }
    
    /* Button styling */
    .stButton > button {
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        border: none;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
    }
    
    /* Feature cards */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        margin-top: 2rem;
    }
    
    .feature-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        border: 2px solid #e0e7ff;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        border-color: #667eea;
        transform: translateY(-4px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #F6F7F9;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: #F6F7F9;
        font-size: 0.9rem;
    }
    
    /* Benefits section */
    .benefits-section {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
        border-radius: 16px;
        padding: 2rem;
        margin-top: 2rem;
    }
    
    .benefit-item {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1rem;
        padding: 1rem;
        background: white;
        border-radius: 12px;
    }
    
    .benefit-icon {
        font-size: 2rem;
        min-width: 50px;
    }
    
    .benefit-text {
        color: #F6F7F9;
        font-weight: 600;
    }
    
    /* Alert styling */
    .stAlert {
        border-radius: 12px;
        border: none;
        padding: 1rem;
    }
    
    /* Success message */
    div[data-testid="stSuccess"] {
        background: #d4edda;
        color: #155724;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Error message */
    div[data-testid="stError"] {
        background: #f8d7da;
        color: #721c24;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Info message */
    div[data-testid="stInfo"] {
        background: #d1ecf1;
        color: #0c5460;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Form labels */
    .stTextInput > label, .stSelectbox > label {
        font-weight: 600;
        color: #F5F8FC;
        margin-bottom: 0.5rem;
    }
    
    /* Divider */
    hr {
        margin: 2rem 0;
        border: none;
        border-top: 2px solid #e0e7ff;
    }
</style>
""", unsafe_allow_html=True)

# Main content
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("""
    <div class="logo-section">
        <div class="logo-icon">📈</div>
        <h1 class="logo-title">TradeAnalytics Pro</h1>
        <p class="logo-subtitle">Professional Financial Analysis Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features grid
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Real-Time Analysis</div>
            <div class="feature-desc">Live market data and technical indicators</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🔮</div>
            <div class="feature-title">AI Predictions</div>
            <div class="feature-desc">30-day price forecasts powered by ML</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">CAPM Analysis</div>
            <div class="feature-desc">Portfolio risk and return calculations</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">💼</div>
            <div class="feature-title">Portfolio Tools</div>
            <div class="feature-desc">Track and optimize your investments</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Benefits section
    st.markdown("""
    <div class="benefits-section">
        <h3 style="color: #F5F8FC; margin-bottom: 1.5rem; text-align: center;">Why Choose Us?</h3>
        <div class="benefit-item">
            <div class="benefit-icon">✅</div>
            <div class="benefit-text">Free 14-day trial with full access</div>
        </div>
        <div class="benefit-item">
            <div class="benefit-icon">🔒</div>
            <div class="benefit-text">Bank-level security & encryption</div>
        </div>
        <div class="benefit-item">
            <div class="benefit-icon">📱</div>
            <div class="benefit-text">Access anywhere, anytime</div>
        </div>
        <div class="benefit-item">
            <div class="benefit-icon">🎯</div>
            <div class="benefit-text">Professional-grade tools</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Create tabs for Login and Register
    tab1, tab2 = st.tabs(["🔐 Login", "✨ Create Account"])
    
    with tab1:
        st.markdown("### Welcome Back!")
        st.markdown("Sign in to access your dashboard")
        st.markdown("<br>", unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("👤 Username", placeholder="Enter your username")
            password = st.text_input("🔑 Password", type="password", placeholder="Enter your password")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_btn1, col_btn2 = st.columns(2)
            with col_btn1:
                submit_login = st.form_submit_button("🚀 Sign In", use_container_width=True, type="primary")
            with col_btn2:
                forgot_pw = st.form_submit_button("🔄 Forgot Password?", use_container_width=True)
            
            if submit_login:
                if username and password:
                    with st.spinner("Authenticating..."):
                        success, result = st.session_state.auth_manager.authenticate_user(username, password)
                        if success:
                            st.session_state.user_authenticated = True
                            st.session_state.user_data = result
                            st.success(f"✅ Welcome back, {result['full_name']}!")
                            st.balloons()
                            st.markdown("Redirecting to dashboard...")
                            # Redirect to main app
                            st.switch_page("Trading_App.py")
                        else:
                            st.error(f"❌ {result}")
                else:
                    st.error("⚠️ Please enter both username and password")
            
            if forgot_pw:
                st.info("📧 Password reset functionality coming soon! Please contact support.")
    
    with tab2:
        st.markdown("### Join TradeAnalytics Pro")
        st.markdown("Create your account in seconds")
        st.markdown("<br>", unsafe_allow_html=True)
        
        with st.form("register_form", clear_on_submit=False):
            col1, col2 = st.columns(2)
            
            with col1:
                reg_username = st.text_input("👤 Username*", placeholder="Choose a username")
                reg_email = st.text_input("📧 Email*", placeholder="your@email.com")
            
            with col2:
                reg_full_name = st.text_input("👨‍💼 Full Name*", placeholder="John Doe")
                user_type = st.selectbox("🏢 Account Type", 
                                       ["individual", "professional", "institutional"],
                                       format_func=lambda x: x.title())
            
            reg_password = st.text_input("🔑 Password*", type="password", 
                                        placeholder="Min 6 characters")
            reg_confirm_password = st.text_input("🔒 Confirm Password*", type="password",
                                                placeholder="Re-enter password")
            
            st.markdown("<small>*Required fields</small>", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            
            submit_register = st.form_submit_button("✨ Create Account", 
                                                   use_container_width=True, 
                                                   type="primary")
            
            if submit_register:
                if all([reg_username, reg_email, reg_password, reg_full_name]):
                    if reg_password == reg_confirm_password:
                        if len(reg_password) >= 6:
                            with st.spinner("Creating your account..."):
                                success, message = st.session_state.auth_manager.create_user(
                                    reg_username, reg_email, reg_password, reg_full_name, user_type
                                )
                                if success:
                                    st.success(f"✅ {message}")
                                    st.balloons()
                                    st.info("🎉 Account created! Please switch to the Login tab to sign in.")
                                else:
                                    st.error(f"❌ {message}")
                        else:
                            st.error("⚠️ Password must be at least 6 characters long")
                    else:
                        st.error("⚠️ Passwords do not match")
                else:
                    st.error("⚠️ Please fill in all required fields")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: white; padding: 2rem;">
    <p style="font-size: 0.9rem; opacity: 0.9;">
        © 2025 TradeAnalytics Pro. All rights reserved.
    </p>
    <p style="font-size: 0.8rem; opacity: 0.8; margin-top: 0.5rem;">
        <strong>Disclaimer:</strong> For educational purposes only. Not financial advice.
    </p>
</div>
""", unsafe_allow_html=True)