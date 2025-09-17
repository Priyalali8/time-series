import streamlit as st

st.set_page_config(
    page_title="Trading App",
    page_icon="📈", 
    layout="wide"
)

st.title("Trading Guide App 📊")

st.header("We provide the Greatest platform for you to collect all information prior to investing in stocks.")

st.image("app.jpeg")

st.markdown("## We provide the following services:")

# Create columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 1️⃣ Stock Information")
    st.write("Through this page, you can see all the information about a stock.")
    
    st.markdown("### 2️⃣ Stock Price Prediction")
    st.write("You can explore predicted closing prices for the next 30 days based on historical stock data and advanced forecasting models. Use this tool to gain valuable insights into market trends and make informed investment decisions.")

with col2:
    st.markdown("### 3️⃣ Capital Asset Pricing Model (CAPM) Return")
    st.write("Discover how the capital asset pricing model (CAPM) calculates the expected return of different stocks based on its risk and market performance.")

    st.markdown("### 4️⃣ CAPM Beta")
    st.write("Calculate the Beta and Expected return for Individual Stock.")

# Add some additional information
st.markdown("---")
st.markdown("## How to Navigate")
st.info("""
📍 **Use the sidebar** to navigate between different pages of the application:
- **Stock Analysis** - View detailed stock information
- **Stock Prediction** - Get price predictions for the next 30 days  
- **CAPM Return** - Calculate expected returns using CAPM model
- **CAPM Beta** - Analyze individual stock beta values
""")

# Add footer
st.markdown("---")
st.markdown("*Built with Streamlit - Your comprehensive trading analysis platform*")