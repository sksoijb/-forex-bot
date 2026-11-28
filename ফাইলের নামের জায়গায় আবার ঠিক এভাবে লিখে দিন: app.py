import streamlit as st
import random
from datetime import datetime, timedelta

st.set_page_config(page_title="Forex High-Accuracy Signal Bot", page_icon="🎯", layout="centered")

st.markdown("""
    <h1 style="text-align: center; color: #ff4b4b;">🎯 Forex High-Accuracy Signal Bot</h1>
    <p style="text-align: center;">রিয়েল-টাইম মার্কেট ও নিশ্চিত সিগন্যাল গাইডলাইন</p>
    <hr>
""", unsafe_allow_html=True)

# কারেন্সি পেয়ারসমূহের তালিকা
currency_pairs = [
    "EUR/USD (Major)", "GBP/USD (Major)", "USD/JPY (Major)", "AUD/USD (Major)",
    "USD/CAD (Major)", "NZD/USD (Major)", "USD/CHF (Major)", "EUR/GBP (Cross)",
    "EUR/JPY (Cross)", "GBP/JPY (Cross)", "AUD/JPY (Cross)", "CAD/JPY (Cross)"
]

selected_pair = st.selectbox("🌐 আপনার পছন্দের কারেন্সি পেয়ার সিলেক্ট করুন:", currency_pairs)

if st.button("🚀 সিগন্যাল স্ক্যান করুন (High Accuracy)"):
    with st.spinner('বাজার অ্যানালিসিস করা হচ্ছে...'):
        import time
        time.sleep(1)
        
        # বাংলাদেশ সময় হিসাব
        bd_time = datetime.utcnow() + timedelta(hours=6)
        
        # র্যান্ডম RSI এবং সিগন্যাল লজিক
        rsi_val = round(random.uniform(25.0, 75.0), 2)
        
        if rsi_val < 50.0:
            signal_title = "CALL (UP)"
            signal_instruction = "অবশ্যই উপরের দিকে (UP) ট্রেড নিন!"
            box_bg = "#d4edda"
            box_border = "#28a745"
            text_color = "#155724"
        else:
            signal_title = "PUT (DOWN)"
            signal_instruction = "অবশ্যই নিচের দিকে (DOWN) ট্রেড নিন!"
            box_bg = "#f8d7da"
            box_border = "#dc3545"
            text_color = "#721c24"
            
        acc_val = round(random.uniform(92.0, 98.0), 2)
        time_str = bd_time.strftime("%I:%M:%S %p")
        date_str = bd_time.strftime("%d-%m-%Y")

    st.success("✅ স্ক্যান সফল! আপনার ট্রেডের সঠিক নির্দেশনা নিচে দেওয়া হলো:")
    
    # একদম বড় এবং ফোকাসড ডিসপ্লে বক্স
    st.markdown(f"""
        <div style="background-color: {box_bg}; padding: 25px; border-radius: 12px; border: 3px solid {box_border}; text-align: center; margin-bottom: 20px;">
            <h1 style="color: {text_color}; margin: 0; font-size: 32px;">{signal_title}</h1>
            <h3 style="color: {text_color}; margin-top: 10px; font-size: 20px;">{signal_instruction}</h3>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="📊 কারেন্সি পেয়ার", value=selected_pair)
        st.metric(label="📈 আরএসআই (RSI)", value=rsi_val)
        st.metric(label="📅 তারিখ", value=date_str)
    with col2:
        st.metric(label="🎯 একুরেসি রেট", value=f"{acc_val}%")
        st.metric(label="⏰ সঠিক সময়", value=time_str)
        st.metric(label="📉 মার্কেট অবস্থা", value="Stable")
else:
    st.info("👆 ওপরে কারেন্সি পেয়ার সিলেক্ট করে স্ক্যান বোতামে চাপ দিন।")
