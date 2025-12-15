import streamlit as st
import time
import datetime

# Simple test to verify countdown works
st.title("🔒 Login Attempt Limiter - Test")

# Initialize session state
if 'failed_attempts' not in st.session_state:
    st.session_state.failed_attempts = 0
if 'lockout_time' not in st.session_state:
    st.session_state.lockout_time = None

# Check if account is locked
def is_locked():
    if st.session_state.failed_attempts >= 3 and st.session_state.lockout_time:
        elapsed = (datetime.datetime.now() - st.session_state.lockout_time).total_seconds()
        if elapsed < 60:
            return True, int(60 - elapsed)
        else:
            # Unlock
            st.session_state.failed_attempts = 0
            st.session_state.lockout_time = None
            return False, 0
    return False, 0

locked, seconds_left = is_locked()

# Show countdown if locked
if locked:
    st.error(f"🔒 **Account Locked!**")
    st.warning(f"⏰ Please wait **{seconds_left}** seconds")
    
    # Progress bar
    progress = 1 - (seconds_left / 60)
    st.progress(progress)
    
    # Auto refresh every second
    time.sleep(1)
    st.rerun()
else:
    st.success("✅ Account unlocked - ready to login")
    
    # Login form
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("🚀 Login"):
        # Simulate wrong password
        if password == "correct":
            st.success("✅ Login successful!")
            st.session_state.failed_attempts = 0
            st.session_state.lockout_time = None
        else:
            st.session_state.failed_attempts += 1
            attempts_left = 3 - st.session_state.failed_attempts
            
            if attempts_left > 0:
                st.error(f"❌ Wrong password! {attempts_left} attempts remaining")
            else:
                st.session_state.lockout_time = datetime.datetime.now()
                st.error("🔒 Account locked for 60 seconds!")
            
            time.sleep(0.5)
            st.rerun()

# Debug info
st.divider()
st.caption(f"Failed attempts: {st.session_state.failed_attempts}")
if st.session_state.lockout_time:
    st.caption(f"Locked at: {st.session_state.lockout_time}")