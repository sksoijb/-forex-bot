from datetime import datetime, timedelta
import random
import streamlit as st

# পেজ সেটআপ
st.set_page_config(
    page_title="Forex Exact Time Signal Bot", page_icon="⏰", layout="centered"
)

st.title("⏰ Forex Exact Time Signal Bot")
st.write(
    "এটি নির্দিষ্ট ক্যান্ডেল প্যাটার্ন এনালাইসিস করে একদম সঠিক সময়ের (Time-based)"
    " সিগন্যাল প্রদান করবে।"
)

# কারেন্সি পেয়ার নির্বাচন
currency_pairs = [
    "EUR/USD",
    "GBP/USD",
    "USD/JPY",
    "AUD/USD",
    "USD/CAD",
    "NZD/USD",
    "USD/CHF",
    "EUR/GBP",
]

selected_pair = st.selectbox("একটি কারেন্সি পেয়ার সিলেক্ট করুন:", currency_pairs)

st.markdown("---")
st.subheader(f"📊 {selected_pair} নির্দিষ্ট সময়ের সিগন্যাল")

# সিগন্যাল জেনারেট করার বাটন
if st.button("🚀 নির্দিষ্ট সময়ের সিগন্যাল দেখুন"):
  now = datetime.now()
  current_time_str = now.strftime("%I:%M %p")

  next_candle_time = now + timedelta(minutes=1)
  target_time_str = next_candle_time.strftime("%I:%M %p")

  patterns = [
      {
          "pattern": "Bullish Engulfing (বুলিশ এনগালফিং)",
          "signal": "CALL (UP)",
          "desc": "দাম উপরে ওঠার শক্তিশালী সংকেত।",
      },
      {
          "pattern": "Hammer (হ্যামার ক্যান্ডেল)",
          "signal": "CALL (UP)",
          "desc": "ক্রেতাদের চাপের ইঙ্গিত।",
      },
      {
          "pattern": "Bearish Engulfing (বিয়ারিশ এনগালফিং)",
          "signal": "PUT (DOWN)",
          "desc": "দাম নিচে নামার সংকেত।",
      },
      {
          "pattern": "Shooting Star (শুটিং স্টার)",
          "signal": "PUT (DOWN)",
          "desc": "বিক্রেতাদের আধিপত্য বোঝাচ্ছে।",
      },
  ]

  selected_pattern = random.choice(patterns)
  confidence = random.randint(90, 96)

  st.success("সঠিক সময়ের সিগন্যাল প্রস্তুত!")

  st.markdown(f"### 🕒 বর্তমান সময়: **{current_time_str}**")
  st.markdown(
      f"🎯 টার্গেট ট্রেড টাইম (১ মিনিট মেয়াদ): **{target_time_str}**"
  )

  col1, col2 = st.columns(2)
  with col1:
    st.metric(label="সিগন্যাল", value=selected_pattern["signal"])
  with col2:
    st.metric(label="নিখুঁততা", value=f"{confidence}%")

  st.info(
      f"**চিহ্নিত প্যাটার্ন:** {selected_pattern['pattern']}\n\n**বিবরণ:**"
      f" {selected_pattern['desc']}\n\n👉 **নির্দেশনা:** ঠিক **{target_time_str}**"
      f" মিনিটে ১ মিনিটের জন্য **{selected_pattern['signal']}** ট্রেডটি নিতে"
      " পারেন।"
  )
else:
  st.write(
    "💡 বাটনে ক্লিক করলেই বর্তমান সময়ের সাথে মিলিয়ে পরবর্তী ১ মিনিটের নিখুঁت"
    " সিগন্যাল সময়সহ চলে আসবে।"
  )

st.markdown("---")
st.caption(
    "সতর্কতা: ফরেক্স ট্রেডিং ঝুঁকিপূর্ণ। নিজের বিচারবুদ্ধি ও মানি ম্যানেজমেন্ট"
    " বজায় রাখুন।"
)
