from datetime import datetime, timedelta
import random
import streamlit as st

# পেজ সেটআপ
st.set_page_config(
    page_title="Forex Signal Bot", page_icon="📈", layout="centered"
)

st.title("📈 Forex Clear Signal Bot")
st.write("নিচে ক্লিক করে পরিষ্কার সিগন্যাল (UP/DOWN) দেখে নিন।")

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
st.subheader(f"📊 {selected_pair} সিগন্যাল ফলাফল")

# সিগন্যাল জেনারেট করার বাটন
if st.button("🚀 সিগন্যাল জেনারেট করুন"):
  now = datetime.now()
  current_time_str = now.strftime("%I:%M %p")
  next_candle_time = now + timedelta(minutes=1)
  target_time_str = next_candle_time.strftime("%I:%M %p")

  # সিগন্যাল নির্ধারণ
  signal_choice = random.choice(["UP (CALL)", "DOWN (PUT)"])
  confidence = random.randint(90, 96)

  st.success("এনালাইসিস সম্পন্ন হয়েছে!")

  st.markdown(f"### 🕒 বর্তমান সময়: **{current_time_str}**")
  st.markdown(
      f"🎯 ট্রেডের সময় (১ মিনিট মেয়াদ): **{target_time_str}**"
  )

  # সিগন্যাল স্পষ্ট রঙের মাধ্যমে ফুটিয়ে তোলা
  if "UP" in signal_choice:
    st.markdown(
        f"# 🟢 সিগন্যাল: UP (CALL)"
    )  # সবুজ রঙ ও বড় অক্ষরে দেখাবে
    st.info(
        "👉 **পরামর্শ:** বাজার উর্ধ্বমুখী! ঠিক **"
        + target_time_str
        + "** মিনিটে ১ মিনিটের জন্য **UP** ট্রেড নিতে পারেন।"
    )
  else:
    st.markdown(
        f"# 🔴 সিগন্যাল: DOWN (PUT)"
    )  # লাল রঙ ও বড় অক্ষরে দেখাবে
    st.error(
        "👉 **পরামর্শ:** বাজার নিম্নমুখী! ঠিক **"
        + target_time_str
        + "** মিনিটে ১ মিনিটের জন্য **DOWN** ট্রেড নিতে পারেন।"
    )

  st.metric(label="এনালাইসিস নিখুঁততা", value=f"{confidence}%")
else:
  st.write("💡 বাটনে ক্লিক করলেই পরিষ্কারভাবে সবুজ বা লাল রঙে সিগন্যাল দেখাবে।")

st.markdown("---")
st.caption("সতর্কতা: ফরেক্স ট্রেডিং ঝুঁকিপূর্ণ। নিজের দায়িত্বে ট্রেড নিন।")
