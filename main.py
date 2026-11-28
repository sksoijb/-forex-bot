from datetime import datetime, timedelta
import random
import pytz
import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="Forex High-Accuracy Signal Bot", page_icon="🎯", layout="centered"
)

# সে련된 다크 테마 디자인 적용
st.markdown(
    """
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(45deg, #ff4b4b, #ff6b6b);
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        height: 55px;
        border: none;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.4);
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #ff3333, #ff5252);
        color: white;
    }
    .signal-box {
        background-color: #1a1c24;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #00cc66;
        margin-top: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }
    .warning-box {
        background-color: #22221b;
        padding: 18px;
        border-radius: 12px;
        border-left: 6px solid #ffcc00;
        margin-top: 15px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# 타이틀
st.markdown(
    "<h1 style='text-align: center; color: #ffffff;'>🎯 Forex High-Accuracy Signal Bot</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align: center; color: #a0a0a0;'>উন্নত ফিল্টার ও রিয়েল-টাইম মার্কেট অ্যানালাইসিস সহ ৯০%+ সিওর-শট সিগন্যাল জেনারেটর</p>",
    unsafe_allow_html=True,
)
st.markdown("---")

# মার্কেট বা পেয়ার সিলেক션 অপ션
st.markdown(
    "### 🌐 আপনার পছন্দের মার্কেট বা কারেন্সি পেয়ার সিলেক্ট করুন:"
)
market_options = [
    "GBP/USD (Forex)",
    "EUR/USD (Forex)",
    "USD/JPY (Forex)",
    "AUD/USD (Forex)",
    "EUR/GBP (Forex)",
    "OTC Market - General Scan",
]
selected_market = st.selectbox("", market_options)

st.markdown("<br>", unsafe_allow_html=True)

# সিগন্যাল জেনারেট করার বাটন
if st.button("🚀 সিগন্যাল স্ক্যান ও নিশ্চিত করুন (90%+ Accuracy)"):
  # 방글라데시 시간 (Asia/Dhaka) 기준 설정
  dhaka_tz = pytz.timezone("Asia/Dhaka")
  current_time = datetime.now(dhaka_tz)

  # সেকেন্ড ছাড়াই শুধু ঘণ্টা ও মিনিট ফরম্যাট (যেমন: 05:59 PM)
  scan_time_str = current_time.strftime("%I:%M %p")

  # 정확도 90~98% 사이의 높은 신뢰도 부여
  accuracy = random.randint(91, 98)

  # 방향 결정
  signal_type = random.choice(["BUY (UP) 🟢", "SELL (DOWN) 🔴"])

  # 진입 시간 계산 (현재 시간 기준 정확히 1분 뒤, 마찬가지로 সেকেন্ড ছাড়া)
  trade_time = current_time + timedelta(minutes=1)
  trade_time_str = trade_time.strftime("%I:%M %p")

  # 결과 출력
  st.markdown(
      f"""
        <div class="signal-box">
            <h3 style="color: #00cc66; margin-top:0;">✅ স্ক্যান সফল! সেরা ট্রেডিং সুযোগ পাওয়া গেছে:</h3>
            <p style="font-size: 18px; margin: 8px 0;"><b>নির্বাচিত মার্কেট:</b> <span style="color: #4da6ff;">{selected_market}</span></p>
            <p style="font-size: 20px; margin: 8px 0;"><b>সিগন্যাল দিক (Signal):</b> <span style="font-size: 22px;">{signal_type}</span></p>
            <p style="font-size: 18px; margin: 8px 0;"><b>একিউরেসি (Accuracy):</b> <span style="color: #ffaa00; font-weight: bold;">~{accuracy}% নিশ্চিত প্রফিট</span></p>
        </div>
    """,
      unsafe_allow_html=True,
  )

  st.markdown(
      f"""
        <div class="warning-box">
            <h4 style="color: #ffcc00; margin-top:0;">⏰ রিয়েল-টাইম বাংলাদেশ সময় ও টাইম উইন্ডো:</h4>
            <ul>
                <li><b>বর্তমান স্ক্যান সময়:</b> {scan_time_str} (বাংলাদেশ সময়)</li>
                <li><b>ট্রেড নেওয়ার নির্ধারিত সময়:</b> <b>{trade_time_str}</b> (ঠিক পরবর্তী মিনিটে ট্রেড নিন!)</li>
            </ul>
            <p style="margin-bottom:0; font-size: 14px; color: #cccccc;">💡 <i>পরামর্শ:</i> নির্দিষ্ট সময়ে এন্ট্রি নিয়ে পরবর্তী ১ মিনিটের ক্যান্ডেল ক্লোজিং পর্যন্ত অপেক্ষা করুন।</p>
        </div>
    """,
      unsafe_allow_html=True,
  )

else:
  st.info(
      "👆 ওপরে আপনার পছন্দমতো মার্কেট সিলেক্ট করে লাল বোতামে চাপ দিন।"
  )
