import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Stock Market Basics - TradeAnalytics Pro",
    page_icon="📖",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .lesson-card {
        background: white;
        padding: 2.5rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        margin-bottom: 2rem;
        border-left: 6px solid #667eea;
        transition: transform 0.3s ease;
    }
    
    .lesson-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
    }
    
    .lesson-card h2 {
        color: #1a365d;
        font-size: 2.2rem;
        margin-bottom: 1.5rem;
        font-weight: 800;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
    }
    
    .lesson-card h3 {
        color: #667eea;
        font-size: 1.6rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
        font-weight: 700;
    }
    
    .lesson-card p {
        color: #2d3748;
        font-size: 1.1rem;
        line-height: 1.9;
        margin-bottom: 1.2rem;
    }
    
    .lesson-card ul, .lesson-card ol {
        color: #2d3748;
        font-size: 1.05rem;
        line-height: 1.9;
        margin-left: 2rem;
        margin-bottom: 1.5rem;
    }
    
    .lesson-card li {
        margin-bottom: 0.8rem;
    }
    
    .key-term {
        background: linear-gradient(135deg, #f0f4ff 0%, #e6f0ff 100%);
        padding: 1.8rem;
        border-radius: 12px;
        border-left: 5px solid #667eea;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.1);
    }
    
    .key-term strong {
        color: #667eea;
        font-size: 1.2rem;
    }
    
    .tip-box {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        padding: 1.8rem;
        border-radius: 12px;
        border-left: 5px solid #4caf50;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(76, 175, 80, 0.1);
    }
    
    .warning-box {
        background: linear-gradient(135deg, #fff3e0 0%, #ffe0b2 100%);
        padding: 1.8rem;
        border-radius: 12px;
        border-left: 5px solid #ff9800;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(255, 152, 0, 0.1);
    }
    
    .video-card {
        background: linear-gradient(135deg, #fce4ec 0%, #f8bbd0 100%);
        padding: 1.8rem;
        border-radius: 12px;
        border-left: 5px solid #e91e63;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(233, 30, 99, 0.1);
    }
    
    .video-card h4 {
        color: #c2185b;
        font-size: 1.3rem;
        margin-bottom: 1rem;
    }
    
    .video-link {
        display: inline-block;
        background: #e91e63;
        color: white !important;
        padding: 10px 20px;
        border-radius: 8px;
        text-decoration: none;
        margin: 5px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .video-link:hover {
        background: #c2185b;
        transform: scale(1.05);
    }
    
    .quiz-card {
        background: linear-gradient(135deg, #f5f5f5 0%, #e0e0e0 100%);
        padding: 1.8rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        border-left: 5px solid #9c27b0;
    }
    
    .header-section {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .header-section h1 {
        color: #1a365d;
        font-size: 3.5rem;
        font-weight: 900;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .header-section p {
        color: #5a6c7d;
        font-size: 1.4rem;
        font-weight: 500;
    }
    
    .progress-bar {
        background: #e0e0e0;
        border-radius: 10px;
        height: 25px;
        overflow: hidden;
        margin: 1rem 0;
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .progress-fill {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        height: 100%;
        transition: width 0.5s ease;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        transition: transform 0.3s ease;
    }
    
    .info-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
    }
    
    .info-card h3 {
        color: #667eea;
        margin-bottom: 1rem;
        font-size: 1.4rem;
    }
    
    .info-card ul {
        list-style: none;
        padding: 0;
    }
    
    .info-card a {
        color: #667eea;
        text-decoration: none;
        font-size: 1.05rem;
        transition: color 0.3s ease;
    }
    
    .info-card a:hover {
        color: #764ba2;
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

# Header
col1, col2 = st.columns([4, 1])

with col1:
    st.markdown("""
        <div class="header-section">
            <h1>📖 Stock Market Basics</h1>
            <p>Master fundamental concepts of stock trading with interactive lessons and video tutorials</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("← Back to Home", use_container_width=True):
        st.switch_page("Trading_App.py")

# Progress tracking
if 'lesson_progress' not in st.session_state:
    st.session_state.lesson_progress = 0

# Sidebar navigation
with st.sidebar:
    st.markdown("## 📚 Course Navigation")
    
    lessons = [
        "Introduction to Stock Markets",
        "Understanding Stocks",
        "How Stock Markets Work",
        "Types of Stock Orders",
        "Investment Strategies",
        "Risk Management",
        "Getting Started"
    ]
    
    selected_lesson = st.radio("Select Lesson:", lessons)
    
    st.markdown("---")
    st.markdown("### Your Progress")
    progress = (st.session_state.lesson_progress / len(lessons)) * 100
    st.markdown(f"""
        <div class="progress-bar">
            <div class="progress-fill" style="width: {progress}%"></div>
        </div>
        <p style="text-align: center; color: white; font-weight: 600; margin-top: 0.5rem;">{progress:.0f}% Complete</p>
    """, unsafe_allow_html=True)
    
    if st.button("✓ Mark as Complete", use_container_width=True):
        st.session_state.lesson_progress = min(st.session_state.lesson_progress + 1, len(lessons))
        st.rerun()
    
    if st.button("🔄 Reset Progress", use_container_width=True):
        st.session_state.lesson_progress = 0
        st.rerun()

# Main content based on selected lesson
if selected_lesson == "Introduction to Stock Markets":
    st.markdown("""
        <div class="lesson-card">
            <h2>📊 What is the Stock Market?</h2>
            <p>
                The stock market is a network of exchanges where investors buy and sell shares of publicly traded companies. 
                It's one of the most important components of a free-market economy, allowing companies to raise capital and 
                investors to own a piece of those companies and potentially benefit from their growth.
            </p>
            <h3>Why Does the Stock Market Exist?</h3>
            <p>The stock market serves several crucial purposes:</p>
            <ul>
                <li><strong>Capital Formation:</strong> Companies can raise money to fund expansion and innovation</li>
                <li><strong>Wealth Creation:</strong> Investors can build wealth over time through ownership in successful companies</li>
                <li><strong>Price Discovery:</strong> Market forces determine fair value for companies</li>
                <li><strong>Liquidity:</strong> Investors can easily buy and sell shares</li>
                <li><strong>Economic Indicator:</strong> Market performance reflects overall economic health</li>
            </ul>
            <div class="key-term">
                <strong>💡 Key Term:</strong> A <strong>stock exchange</strong> is a marketplace where securities are bought and sold. 
                Major exchanges include the New York Stock Exchange (NYSE) and NASDAQ.
            </div>
            <h3>Brief History</h3>
            <p>
                The concept of stock trading dates back to the 1600s with the Dutch East India Company. The modern stock 
                market has evolved significantly:
            </p>
            <ul>
                <li><strong>1792:</strong> New York Stock Exchange founded under a buttonwood tree on Wall Street</li>
                <li><strong>1971:</strong> NASDAQ becomes first electronic stock market</li>
                <li><strong>2000s:</strong> Online trading makes investing accessible to everyone</li>
                <li><strong>Today:</strong> High-frequency trading and global interconnected markets</li>
            </ul>
            <div class="tip-box">
                <strong>💡 Did You Know?</strong> The term "bull market" (rising prices) and "bear market" (falling prices) 
                may come from the way these animals attack - bulls thrust upward with horns, bears swipe downward with paws.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Recommended Video Tutorials</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Watch these beginner-friendly videos to understand stock market basics:</p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=p7HKvqRI_Bo" target="_blank" class="video-link">
                📺 Stock Market For Beginners (10 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=wIDFGKh0jvE" target="_blank" class="video-link">
                📺 How Stock Market Works (15 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "Understanding Stocks":
    st.markdown("""
        <div class="lesson-card">
            <h2>📈 What Are Stocks?</h2>
            
            <p>
                A stock (also called a share or equity) represents ownership in a company. When you buy a stock, 
                you become a shareholder and own a small piece of that company.
            </p>
            
            <h3>Types of Stocks</h3>
            
            <p><strong>1. Common Stock</strong></p>
            <ul>
                <li>Voting rights in company decisions</li>
                <li>Potential for dividends (company profit distributions)</li>
                <li>Capital appreciation potential</li>
                <li>Higher risk but higher potential returns</li>
            </ul>
            
            <p><strong>2. Preferred Stock</strong></p>
            <ul>
                <li>Fixed dividend payments</li>
                <li>Priority over common stock in bankruptcy</li>
                <li>Usually no voting rights</li>
                <li>Less volatile than common stock</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Key Term:</strong> <strong>Dividend</strong> - A portion of company profits paid to shareholders, 
                usually quarterly. Not all companies pay dividends.
            </div>
            
            <h3>How Stock Prices Work</h3>
            
            <p>Stock prices are determined by supply and demand:</p>
            
            <ul>
                <li><strong>More buyers than sellers:</strong> Price goes up ⬆️</li>
                <li><strong>More sellers than buyers:</strong> Price goes down ⬇️</li>
                <li><strong>Company performance:</strong> Good news increases demand</li>
                <li><strong>Economic factors:</strong> Interest rates, inflation affect prices</li>
                <li><strong>Market sentiment:</strong> Investor emotions drive short-term movements</li>
            </ul>
            
            <h3>Stock Categories</h3>
            
            <p><strong>By Market Capitalization:</strong></p>
            <ul>
                <li><strong>Large-cap:</strong> Over $10 billion (e.g., Apple, Microsoft) - More stable</li>
                <li><strong>Mid-cap:</strong> $2-10 billion - Balance of growth and stability</li>
                <li><strong>Small-cap:</strong> Under $2 billion - Higher risk, higher growth potential</li>
            </ul>
            
            <p><strong>By Style:</strong></p>
            <ul>
                <li><strong>Growth Stocks:</strong> Companies expected to grow faster than market average</li>
                <li><strong>Value Stocks:</strong> Undervalued companies trading below their intrinsic value</li>
                <li><strong>Income Stocks:</strong> Companies with consistent dividend payments</li>
            </ul>
            
            <div class="warning-box">
                <strong>⚠️ Important:</strong> Past performance doesn't guarantee future results. All investments carry risk, 
                including potential loss of principal.
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Learn More About Stocks</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Deep dive into stock fundamentals:</p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=hGX5rYkkkYM" target="_blank" class="video-link">
                📺 What Are Stocks? (12 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=hGX5rYkkkYM" target="_blank" class="video-link">
                📺 Stock Types Explained (10 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "How Stock Markets Work":
    st.markdown("""
        <div class="lesson-card">
            <h2>⚙️ How Stock Markets Operate</h2>
            
            <h3>Market Participants</h3>
            
            <p><strong>1. Investors</strong></p>
            <ul>
                <li><strong>Retail Investors:</strong> Individual investors like you</li>
                <li><strong>Institutional Investors:</strong> Pension funds, mutual funds, hedge funds</li>
                <li><strong>Market Makers:</strong> Provide liquidity by buying and selling</li>
            </ul>
            
            <p><strong>2. Companies</strong></p>
            <ul>
                <li><strong>IPO (Initial Public Offering):</strong> First time selling stock to public</li>
                <li><strong>Secondary Offerings:</strong> Selling additional shares later</li>
                <li><strong>Stock Buybacks:</strong> Companies buying back their own shares</li>
            </ul>
            
            <p><strong>3. Intermediaries</strong></p>
            <ul>
                <li><strong>Brokers:</strong> Facilitate trades between buyers and sellers</li>
                <li><strong>Exchanges:</strong> Provide the marketplace (NYSE, NASDAQ)</li>
                <li><strong>Clearinghouses:</strong> Ensure trades settle properly</li>
            </ul>
            
            <h3>How a Trade Works</h3>
            
            <ol>
                <li><strong>Place Order:</strong> You submit buy/sell order through broker</li>
                <li><strong>Order Routing:</strong> Broker sends order to exchange</li>
                <li><strong>Matching:</strong> Exchange matches your order with opposite order</li>
                <li><strong>Execution:</strong> Trade is completed at agreed price</li>
                <li><strong>Settlement:</strong> Ownership transfers (usually T+2 days)</li>
            </ol>
            
            <div class="key-term">
                <strong>💡 Key Term:</strong> <strong>T+2</strong> means trade date plus 2 business days. This is when 
                the actual transfer of shares and money occurs.
            </div>
            
            <h3>Trading Hours</h3>
            
            <ul>
                <li><strong>Regular Hours:</strong> 9:30 AM - 4:00 PM EST (NYSE)</li>
                <li><strong>Pre-Market:</strong> 4:00 AM - 9:30 AM EST</li>
                <li><strong>After-Hours:</strong> 4:00 PM - 8:00 PM EST</li>
            </ul>
            
            <div class="tip-box">
                <strong>💡 Pro Tip:</strong> Extended hours trading has lower volume and higher volatility. 
                Beginners should stick to regular trading hours.
            </div>
            
            <h3>Market Indices</h3>
            
            <p>Indices track the performance of groups of stocks:</p>
            
            <ul>
                <li><strong>S&P 500:</strong> 500 largest US companies - broad market indicator</li>
                <li><strong>Dow Jones Industrial Average:</strong> 30 large US companies</li>
                <li><strong>NASDAQ Composite:</strong> All NASDAQ-listed stocks (tech-heavy)</li>
                <li><strong>Russell 2000:</strong> 2000 small-cap US stocks</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Understanding Market Operations</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Learn how trades are executed:</p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=F3QpgXBtDeo" target="_blank" class="video-link">
                📺 How Trading Works (14 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=xU1bRpM認6o" target="_blank" class="video-link">
                📺 Stock Exchanges Explained (18 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "Types of Stock Orders":
    st.markdown("""
        <div class="lesson-card">
            <h2>📋 Understanding Stock Orders</h2>
            
            <p>
                When you want to buy or sell stocks, you place an order. Understanding different order types 
                is crucial for effective trading.
            </p>
            
            <h3>1. Market Order</h3>
            
            <p>
                Executes immediately at the current market price.
            </p>
            
            <ul>
                <li><strong>Pros:</strong> Guaranteed execution, fast</li>
                <li><strong>Cons:</strong> No price control, may get unfavorable price in volatile markets</li>
                <li><strong>Best for:</strong> Liquid stocks when you want immediate execution</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Example:</strong> You place a market order to buy 100 shares of Apple. 
                If the current price is $180, you'll buy at approximately $180 per share (plus/minus a few cents).
            </div>
            
            <h3>2. Limit Order</h3>
            
            <p>
                Executes only at your specified price or better.
            </p>
            
            <ul>
                <li><strong>Buy Limit:</strong> Maximum price you're willing to pay</li>
                <li><strong>Sell Limit:</strong> Minimum price you're willing to accept</li>
                <li><strong>Pros:</strong> Price control, protection against volatility</li>
                <li><strong>Cons:</strong> May not execute if price doesn't reach your limit</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Example:</strong> Stock is at $50. You set a buy limit order at $48. 
                Order only executes if price drops to $48 or below.
            </div>
            
            <h3>3. Stop-Loss Order</h3>
            
            <p>
                Becomes a market order when stock reaches specified price (stop price).
            </p>
            
            <ul>
                <li><strong>Purpose:</strong> Limit losses or protect profits</li>
                <li><strong>Sell Stop:</strong> Triggers sell when price falls to stop price</li>
                <li><strong>Buy Stop:</strong> Triggers buy when price rises to stop price (rare)</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Example:</strong> You own stock at $100. Set stop-loss at $90. 
                If price drops to $90, it triggers market sell order to prevent further losses.
            </div>
            
            <h3>4. Stop-Limit Order</h3>
            
            <p>
                Combines stop and limit orders. When stop price is reached, becomes a limit order.
            </p>
            
            <ul>
                <li><strong>Two prices:</strong> Stop price (trigger) and limit price (execution)</li>
                <li><strong>Pros:</strong> More control than stop-loss</li>
                <li><strong>Cons:</strong> May not execute if price moves too fast</li>
            </ul>
            
            <h3>Order Duration</h3>
            
            <ul>
                <li><strong>Day Order:</strong> Expires at end of trading day</li>
                <li><strong>Good-Till-Canceled (GTC):</strong> Stays active until executed or canceled</li>
                <li><strong>Immediate-or-Cancel (IOC):</strong> Execute immediately or cancel</li>
                <li><strong>Fill-or-Kill (FOK):</strong> Execute entire order immediately or cancel</li>
            </ul>
            
            <div class="warning-box">
                <strong>⚠️ Warning:</strong> During extreme volatility, stop-loss orders may execute at prices 
                significantly worse than your stop price (called "slippage").
            </div>
            
            <div class="tip-box">
                <strong>💡 Best Practice:</strong> Use limit orders for most trades to control your entry/exit prices. 
                Use market orders only for highly liquid stocks when immediate execution is critical.
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Master Order Types</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Learn when and how to use different orders:</p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=dQX1oHHl-Ok" target="_blank" class="video-link">
                📺 Order Types Explained (16 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=ykj4GCH8bKQ" target="_blank" class="video-link">
                📺 Stop Loss Strategy (12 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "Investment Strategies":
    st.markdown("""
        <div class="lesson-card">
            <h2>🎯 Investment Strategies</h2>
            
            <h3>1. Buy and Hold (Long-Term Investing)</h3>
            
            <p>
                Purchase quality stocks and hold for years, ignoring short-term volatility.
            </p>
            
            <ul>
                <li><strong>Time Horizon:</strong> 5+ years</li>
                <li><strong>Pros:</strong> Lower taxes, lower fees, less stressful, historically proven</li>
                <li><strong>Cons:</strong> Requires patience, vulnerable to market crashes</li>
                <li><strong>Best for:</strong> Retirement accounts, building wealth slowly</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Historical Fact:</strong> The S&P 500 has averaged about 10% annual return over the last 90+ years, 
                despite numerous crashes and recessions.
            </div>
            
            <h3>2. Value Investing</h3>
            
            <p>
                Find undervalued companies trading below their intrinsic worth.
            </p>
            
            <ul>
                <li><strong>Key Metrics:</strong> P/E ratio, P/B ratio, dividend yield</li>
                <li><strong>Famous Practitioners:</strong> Warren Buffett, Benjamin Graham</li>
                <li><strong>Philosophy:</strong> "Buy low, sell high" based on fundamental analysis</li>
                <li><strong>Requires:</strong> Financial statement analysis, patience</li>
            </ul>
            
            <h3>3. Growth Investing</h3>
            
            <p>
                Invest in companies expected to grow faster than market average.
            </p>
            
            <ul>
                <li><strong>Characteristics:</strong> High P/E ratios, reinvest profits, innovative sectors</li>
                <li><strong>Focus:</strong> Revenue growth, market expansion, future potential</li>
                <li><strong>Examples:</strong> Tech startups, biotech, renewable energy</li>
                <li><strong>Risk:</strong> Higher volatility, expensive valuations</li>
            </ul>
            
            <h3>4. Dividend Investing</h3>
            
            <p>
                Focus on stocks that pay regular dividends for passive income.
            </p>
            
            <ul>
                <li><strong>Benefits:</strong> Regular income, lower volatility, compounding through reinvestment</li>
                <li><strong>Look for:</strong> Dividend yield, payout ratio, dividend growth history</li>
                <li><strong>Dividend Aristocrats:</strong> S&P 500 companies with 25+ years of dividend increases</li>
                <li><strong>Ideal for:</strong> Retirees, income-focused investors</li>
            </ul>
            
            <h3>5. Index Fund Investing (Passive)</h3>
            
            <p>
                Invest in funds that track market indices like S&P 500.
            </p>
            
            <ul>
                <li><strong>Pros:</strong> Instant diversification, low fees, matches market returns</li>
                <li><strong>Cons:</strong> Won't beat the market, still subject to market risk</li>
                <li><strong>Warren Buffett's advice:</strong> Most investors should use low-cost index funds</li>
                <li><strong>Popular options:</strong> VOO (Vanguard S&P 500), SPY, QQQ (NASDAQ)</li>
            </ul>
            
            <h3>6. Dollar-Cost Averaging (DCA)</h3>
            
            <p>
                Invest fixed amounts at regular intervals regardless of price.
            </p>
            
            <ul>
                <li><strong>Example:</strong> Invest $500 every month in same stock/fund</li>
                <li><strong>Benefits:</strong> Reduces timing risk, removes emotion, builds discipline</li>
                <li><strong>Drawback:</strong> May underperform lump sum in rising markets</li>
                <li><strong>Best for:</strong> Regular salary earners, beginners</li>
            </ul>
            
            <div class="tip-box">
                <strong>💡 Portfolio Strategy:</strong> Most experts recommend mixing strategies:
                <ul>
                    <li>70% index funds (core holding)</li>
                    <li>20% individual growth/value stocks</li>
                    <li>10% dividend stocks or bonds</li>
                </ul>
                Adjust based on your age, risk tolerance, and goals.
            </div>
            
            <div class="warning-box">
                <strong>⚠️ Avoid These Common Mistakes:</strong>
                <ul>
                    <li>Trying to time the market perfectly</li>
                    <li>Emotional trading based on fear/greed</li>
                    <li>Chasing "hot stocks" or tips</li>
                    <li>Putting all money in one stock</li>
                    <li>Trading too frequently (high fees, taxes)</li>
                </ul>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Investment Strategy Guides</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Learn from successful investors:</p>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=gFQNPmLKj1k" target="_blank" class="video-link">
                📺 Warren Buffett Strategy (20 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=fwe-PjrX23o" target="_blank" class="video-link">
                📺 Index Fund Investing (15 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=WEDIj9JBTC8" target="_blank" class="video-link">
                📺 Dollar-Cost Averaging (10 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "Risk Management":
    st.markdown("""
        <div class="lesson-card">
            <h2>🛡️ Risk Management</h2>
            
            <p>
                Managing risk is more important than chasing returns. Protecting your capital ensures 
                you can continue investing long-term.
            </p>
            
            <h3>1. Diversification</h3>
            
            <p>
                Don't put all eggs in one basket. Spread investments across different assets.
            </p>
            
            <ul>
                <li><strong>By Sector:</strong> Tech, healthcare, finance, consumer goods, energy</li>
                <li><strong>By Geography:</strong> US, international developed, emerging markets</li>
                <li><strong>By Asset Class:</strong> Stocks, bonds, real estate, commodities</li>
                <li><strong>By Company Size:</strong> Large-cap, mid-cap, small-cap</li>
            </ul>
            
            <div class="key-term">
                <strong>💡 Rule of Thumb:</strong> Never put more than 5-10% of your portfolio in any single stock. 
                Even "safe" stocks can fail (remember Enron, Lehman Brothers).
            </div>
            
            <h3>2. Position Sizing</h3>
            
            <p>
                Determine how much to invest in each position based on risk.
            </p>
            
            <ul>
                <li><strong>Risk per trade:</strong> Never risk more than 1-2% of portfolio on single trade</li>
                <li><strong>Example:</strong> $100,000 portfolio, 2% risk = $2,000 maximum loss per trade</li>
                <li><strong>Use stop-losses:</strong> Calculate position size based on stop-loss distance</li>
            </ul>
            
            <h3>3. Setting Stop-Losses</h3>
            
            <p>
                Predetermined exit points to limit losses.
            </p>
            
            <ul>
                <li><strong>Percentage-based:</strong> Sell if stock drops 7-10%</li>
                <li><strong>Technical-based:</strong> Below support levels or moving averages</li>
                <li><strong>Trailing stop:</strong> Moves up with price to lock in gains</li>
                <li><strong>Mental vs actual:</strong> Set actual stop orders to enforce discipline</li>
            </ul>
            
            <h3>4. Risk vs. Reward Ratio</h3>
            
            <p>
                Evaluate potential profit against potential loss before entering trade.
            </p>
            
            <div class="key-term">
                <strong>💡 Example:</strong>
                <ul>
                    <li>Buy stock at $50</li>
                    <li>Stop-loss at $45 (risk: $5)</li>
                    <li>Target price $65 (reward: $15)</li>
                    <li>Risk/Reward ratio: 1:3 (good trade!)</li>
                </ul>
                <strong>Rule:</strong> Only take trades with at least 1:2 risk/reward ratio.
            </div>
            
            <h3>5. Portfolio Allocation</h3>
            
            <p>
                Balance risk based on age and goals.
            </p>
            
            <ul>
                <li><strong>Aggressive (20s-30s):</strong> 90% stocks, 10% bonds</li>
                <li><strong>Moderate (40s-50s):</strong> 70% stocks, 30% bonds</li>
                <li><strong>Conservative (60s+):</strong> 40% stocks, 60% bonds</li>
                <li><strong>Rule of 110:</strong> Bonds% = 110 - Your Age</li>
            </ul>
            
            <h3>6. Emotional Risk Management</h3>
            
            <ul>
                <li><strong>Don't panic sell:</strong> Market dips are normal</li>
                <li><strong>Avoid FOMO:</strong> Don't chase stocks after big runs</li>
                <li><strong>Stick to plan:</strong> Have written investment strategy</li>
                <li><strong>Take breaks:</strong> Don't check portfolio constantly</li>
                <li><strong>Accept losses:</strong> They're part of investing</li>
            </ul>
            
            <div class="warning-box">
                <strong>⚠️ Types of Investment Risk:</strong>
                <ul>
                    <li><strong>Market Risk:</strong> Overall market decline</li>
                    <li><strong>Company Risk:</strong> Individual company problems</li>
                    <li><strong>Liquidity Risk:</strong> Can't sell when needed</li>
                    <li><strong>Inflation Risk:</strong> Purchasing power erosion</li>
                    <li><strong>Interest Rate Risk:</strong> Rising rates hurt stocks</li>
                    <li><strong>Currency Risk:</strong> Foreign exchange fluctuations</li>
                </ul>
            </div>
            
            <div class="tip-box">
                <strong>💡 Emergency Fund First:</strong> Before investing, save 3-6 months expenses in cash. 
                This prevents forced selling during market downturns.
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Risk Management Essentials</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Protect your investments:</p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=1xwhKUwG1vo" target="_blank" class="video-link">
                📺 Portfolio Diversification (14 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=yQOlbfPnVJ8" target="_blank" class="video-link">
                📺 Risk Management Guide (18 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_lesson == "Getting Started":
    st.markdown("""
        <div class="lesson-card">
            <h2>🚀 Getting Started with Stock Investing</h2>
            
            <h3>Step 1: Assess Your Situation</h3>
            
            <ul>
                <li><strong>Emergency Fund:</strong> Have 3-6 months expenses saved</li>
                <li><strong>Pay Off High-Interest Debt:</strong> Credit cards, personal loans</li>
                <li><strong>Define Goals:</strong> Retirement, house, education, wealth building</li>
                <li><strong>Time Horizon:</strong> When will you need the money?</li>
                <li><strong>Risk Tolerance:</strong> How much volatility can you handle?</li>
            </ul>
            
            <h3>Step 2: Choose a Brokerage</h3>
            
            <p><strong>Popular Options:</strong></p>
            <ul>
                <li><strong>Fidelity:</strong> Great research tools, no commission fees</li>
                <li><strong>Charles Schwab:</strong> Excellent customer service, robust platform</li>
                <li><strong>Vanguard:</strong> Best for index fund investors</li>
                <li><strong>Robinhood:</strong> User-friendly, good for beginners</li>
                <li><strong>TD Ameritrade:</strong> Advanced trading tools</li>
            </ul>
            
            <p><strong>What to Look For:</strong></p>
            <ul>
                <li>Commission-free trading</li>
                <li>Low account minimums</li>
                <li>Educational resources</li>
                <li>Easy-to-use platform</li>
                <li>Good mobile app</li>
            </ul>
            
            <h3>Step 3: Open and Fund Account</h3>
            
            <ol>
                <li>Provide personal information (SSN, address, employment)</li>
                <li>Choose account type (Individual, IRA, Roth IRA)</li>
                <li>Link bank account</li>
                <li>Transfer initial investment (start small - $500-$1000)</li>
                <li>Wait 3-5 days for funds to settle</li>
            </ol>
            
            <div class="key-term">
                <strong>💡 Account Types:</strong>
                <ul>
                    <li><strong>Taxable Brokerage:</strong> No tax advantages, full flexibility</li>
                    <li><strong>Traditional IRA:</strong> Tax-deductible contributions, taxed on withdrawal</li>
                    <li><strong>Roth IRA:</strong> After-tax contributions, tax-free growth and withdrawals</li>
                    <li><strong>401(k):</strong> Employer-sponsored, often with matching</li>
                </ul>
            </div>
            
            <h3>Step 4: Make Your First Investment</h3>
            
            <p><strong>For Beginners, Start With:</strong></p>
            
            <ul>
                <li><strong>Index Funds:</strong> VOO (S&P 500), VTI (Total Market)</li>
                <li><strong>Target Date Funds:</strong> Automatically adjusts allocation</li>
                <li><strong>Blue-Chip Stocks:</strong> Large, stable companies (AAPL, MSFT, JNJ)</li>
            </ul>
            
            <p><strong>First Investment Checklist:</strong></p>
            <ol>
                <li>Research the investment thoroughly</li>
                <li>Understand what you're buying</li>
                <li>Start with small amount</li>
                <li>Use limit orders</li>
                <li>Set a stop-loss</li>
                <li>Don't check price every hour</li>
                <li>Have a long-term plan</li>
            </ol>
            
            <h3>Step 5: Build Your Portfolio</h3>
            
            <p><strong>Sample Beginner Portfolio ($10,000):</strong></p>
            <ul>
                <li>$7,000 - S&P 500 Index Fund (VOO)</li>
                <li>$2,000 - Individual stocks (4-5 companies, $400-500 each)</li>
                <li>$1,000 - International Fund (VXUS)</li>
            </ul>
            
            <h3>Step 6: Develop Good Habits</h3>
            
            <ul>
                <li><strong>Invest Regularly:</strong> Set up automatic monthly investments</li>
                <li><strong>Rebalance Annually:</strong> Maintain target allocation</li>
                <li><strong>Keep Learning:</strong> Read books, take courses, follow news</li>
                <li><strong>Track Performance:</strong> Review quarterly, not daily</li>
                <li><strong>Stay Disciplined:</strong> Don't panic sell or chase trends</li>
                <li><strong>Increase Contributions:</strong> Invest raises and bonuses</li>
            </ul>
            
            <div class="tip-box">
                <strong>💡 Recommended Reading:</strong>
                <ul>
                    <li>"The Intelligent Investor" by Benjamin Graham</li>
                    <li>"A Random Walk Down Wall Street" by Burton Malkiel</li>
                    <li>"The Little Book of Common Sense Investing" by John Bogle</li>
                    <li>"One Up On Wall Street" by Peter Lynch</li>
                </ul>
            </div>
            
            <h3>Common Beginner Mistakes to Avoid</h3>
            
            <ul>
                <li>❌ Investing money you need in the next 3-5 years</li>
                <li>❌ Trying to get rich quick</li>
                <li>❌ Following stock tips from social media</li>
                <li>❌ Trading too frequently (fees and taxes add up)</li>
                <li>❌ Investing in things you don't understand</li>
                <li>❌ Ignoring fees (even 1% makes huge difference long-term)</li>
                <li>❌ Not diversifying properly</li>
                <li>❌ Letting emotions drive decisions</li>
            </ul>
            
            <div class="warning-box">
                <strong>⚠️ Remember:</strong> Investing is a marathon, not a sprint. The goal is steady, 
                consistent growth over decades, not quick profits. Warren Buffett made 99% of his wealth 
                after age 50 through patient, disciplined investing.
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # YouTube Video Recommendations
    st.markdown("""
        <div class="video-card">
            <h4>🎥 Getting Started Guides</h4>
            <p style="color: #2d3748; margin-bottom: 1rem;">Complete beginner tutorials:</p>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=gFQNPmLKj1k" target="_blank" class="video-link">
                📺 How to Start Investing (25 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=Xn7KWR9EOGQ" target="_blank" class="video-link">
                📺 Choosing a Broker (12 min)
            </a>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <a href="https://www.youtube.com/watch?v=4gf4Y2U37yM" target="_blank" class="video-link">
                📺 First Stock Purchase (15 min)
            </a>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# Quiz Section
st.markdown("---")
st.markdown("""
    <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);">
        <h2 style="color: #1a365d; text-align: center; margin-bottom: 2rem;">📝 Test Your Knowledge</h2>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

with st.expander("💡 Quiz: Stock Market Basics", expanded=True):
    st.markdown("""
        <div class="quiz-card">
            <p><strong>1. What does it mean to own stock in a company?</strong></p>
        </div>
    """, unsafe_allow_html=True)
    
    answer1 = st.radio(
        "Select answer:",
        ["You own a piece of the company", "You loan money to the company", "You work for the company", "You control the company"],
        key="q1"
    )
    
    if st.button("Check Answer #1", use_container_width=True):
        if answer1 == "You own a piece of the company":
            st.success("✅ Correct! Stock represents ownership in a company.")
        else:
            st.error("❌ Incorrect. Stock represents ownership, not debt or employment.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="quiz-card">
            <p><strong>2. What is the main benefit of diversification?</strong></p>
        </div>
    """, unsafe_allow_html=True)
    
    answer2 = st.radio(
        "Select answer:",
        ["Guarantees profits", "Reduces risk", "Increases returns", "Eliminates all risk"],
        key="q2"
    )
    
    if st.button("Check Answer #2", use_container_width=True):
        if answer2 == "Reduces risk":
            st.success("✅ Correct! Diversification spreads risk across multiple investments.")
        else:
            st.error("❌ Incorrect. Diversification reduces risk but doesn't guarantee profits or eliminate all risk.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="quiz-card">
            <p><strong>3. What is the historical average annual return of the S&P 500?</strong></p>
        </div>
    """, unsafe_allow_html=True)
    
    answer3 = st.radio(
        "Select answer:",
        ["5%", "10%", "15%", "20%"],
        key="q3"
    )
    
    if st.button("Check Answer #3", use_container_width=True):
        if answer3 == "10%":
            st.success("✅ Correct! The S&P 500 has averaged about 10% annually over the long term.")
        else:
            st.error("❌ Incorrect. The historical average is approximately 10% per year.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="quiz-card">
            <p><strong>4. What is a limit order?</strong></p>
        </div>
    """, unsafe_allow_html=True)
    
    answer4 = st.radio(
        "Select answer:",
        ["Executes immediately at market price", "Executes only at specified price or better", "Cancels after one day", "Buys maximum allowed shares"],
        key="q4"
    )
    
    if st.button("Check Answer #4", use_container_width=True):
        if answer4 == "Executes only at specified price or better":
            st.success("✅ Correct! Limit orders give you price control.")
        else:
            st.error("❌ Incorrect. A limit order only executes at your specified price or better.")

# Additional Resources
st.markdown("---")
st.markdown("""
    <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2); margin-bottom: 2rem;">
        <h2 style="color: #1a365d; text-align: center; margin-bottom: 2rem;">📚 Additional Learning Resources</h2>
    </div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="info-card">
            <h3>🎥 Video Playlists</h3>
            <p>Comprehensive video courses</p>
            <ul>
                <li><a href="https://www.youtube.com/playlist?list=PLUl4u3cNGP63B2lDhyKOsImI7FjCf6eDW" target="_blank">📺 MIT OpenCourseWare - Finance</a></li>
                <li><a href="https://www.youtube.com/c/TheFinanceStoryteller" target="_blank">📺 Finance Storyteller</a></li>
                <li><a href="https://www.youtube.com/c/TheSwedishInvestor" target="_blank">📺 The Swedish Investor</a></li>
                <li><a href="https://www.youtube.com/c/RayDalio" target="_blank">📺 Ray Dalio - Economics</a></li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="info-card">
            <h3>📖 Essential Books</h3>
            <p>Must-read investment classics</p>
            <ul>
                <li><a href="https://www.amazon.com/Intelligent-Investor-Definitive-Investing-Essentials/dp/0060555661" target="_blank">📚 The Intelligent Investor</a></li>
                <li><a href="https://www.amazon.com/Random-Walk-Down-Wall-Street/dp/0393358380" target="_blank">📚 Random Walk Down Wall Street</a></li>
                <li><a href="https://www.amazon.com/Little-Book-Common-Sense-Investing/dp/1119404509" target="_blank">📚 Common Sense Investing</a></li>
                <li><a href="https://www.amazon.com/One-Up-Wall-Street-Already/dp/0743200403" target="_blank">📚 One Up On Wall Street</a></li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="info-card">
            <h3>🌐 Top Websites</h3>
            <p>Financial education platforms</p>
            <ul>
                <li><a href="https://www.investopedia.com/" target="_blank">🌐 Investopedia</a></li>
                <li><a href="https://www.morningstar.com/" target="_blank">🌐 Morningstar Research</a></li>
                <li><a href="https://finance.yahoo.com/" target="_blank">🌐 Yahoo Finance</a></li>
                <li><a href="https://www.sec.gov/investor" target="_blank">🌐 SEC Investor Education</a></li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# Premium YouTube Channels Section
st.markdown("---")
st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2); margin-bottom: 2rem;">
        <h2 style="color: white; text-align: center; margin-bottom: 1.5rem;">🎓 Best YouTube Channels for Stock Market Learning</h2>
    </div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="info-card">
            <h3 style="color: #e91e63;">📺 Beginner-Friendly Channels</h3>
            <ul>
                <li><a href="https://www.youtube.com/@TheSwedishInvestor" target="_blank">The Swedish Investor - Animated lessons</a></li>
                <li><a href="https://www.youtube.com/@TheFinanceStoryteller" target="_blank">Finance Storyteller - Clear explanations</a></li>
                <li><a href="https://www.youtube.com/@TheFinancialDiet" target="_blank">The Financial Diet - Personal finance</a></li>
                <li><a href="https://www.youtube.com/@GrahamStephan" target="_blank">Graham Stephan - Practical tips</a></li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="info-card">
            <h3 style="color: #e91e63;">📺 Advanced Learning Channels</h3>
            <ul>
                <li><a href="https://www.youtube.com/@raydalioblog" target="_blank">Ray Dalio - Economic principles</a></li>
                <li><a href="https://www.youtube.com/@TheChartGuys" target="_blank">The Chart Guys - Technical analysis</a></li>
                <li><a href="https://www.youtube.com/@ZipTrader" target="_blank">ZipTrader - Trading strategies</a></li>
                <li><a href="https://www.youtube.com/@FinancialEducation" target="_blank">Financial Education - Market analysis</a></li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# Footer Navigation
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📖 Print Study Guide", use_container_width=True):
        st.info("💡 Tip: Use Ctrl+P (Cmd+P on Mac) to print this page for offline study!")