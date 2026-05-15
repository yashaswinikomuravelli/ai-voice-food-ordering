import streamlit as st
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from menu import menu
from speech import record_voice, voice_to_text, understand_order, calculate_bill

st.set_page_config(
    page_title="AI Voice Food Ordering",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ AI Voice Food Ordering System")
st.markdown("### Hyderabadi Restaurant — Order with your Voice!")
st.divider()

# Show Menu
with st.expander("📋 View Full Menu"):
    col1, col2 = st.columns(2)
    items = list(menu.items())
    half = len(items) // 2
    with col1:
        for name, details in items[:half]:
            st.write(f"**{name.title()}** — Rs.{details['price']}")
    with col2:
        for name, details in items[half:]:
            st.write(f"**{name.title()}** — Rs.{details['price']}")

st.divider()

# Session state to store order
if "order" not in st.session_state:
    st.session_state.order = {"items": []}
if "spoken_text" not in st.session_state:
    st.session_state.spoken_text = ""

# Record button
st.markdown("### 🎙️ Speak Your Order")
st.info("Click the button below and speak your order clearly!")

if st.button("🎙️ Start Recording (5 seconds)", use_container_width=True):
    with st.spinner("🔴 Recording... Speak now!"):
        record_voice(duration=5)
    with st.spinner("🤖 Understanding your order..."):
        text = voice_to_text()
        if text:
            st.session_state.spoken_text = text
            order = understand_order(text)
            st.session_state.order = order

# Show what was heard
if st.session_state.spoken_text:
    st.success(f"🗣️ You said: **{st.session_state.spoken_text}**")

st.divider()

# Show Order & Bill
if st.session_state.order["items"]:
    st.markdown("### 📋 Your Order")
    total = 0
    for item in st.session_state.order["items"]:
        name = item["name"]
        qty = item["quantity"]
        price = menu[name]["price"]
        subtotal = price * qty
        total += subtotal
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"🍛 **{name.title()}**")
        with col2:
            st.write(f"x{qty}")
        with col3:
            st.write(f"Rs.{subtotal}")

    st.divider()
    st.markdown(f"## 💰 Total Bill: Rs.{total}")

    if st.button("🗑️ Clear Order", use_container_width=True):
        st.session_state.order = {"items": []}
        st.session_state.spoken_text = ""
        st.rerun()
else:
    st.markdown("### No order yet — press the mic button and speak! 🎙️")

st.divider()
st.caption("Built with Python + Streamlit + Speech Recognition | AI Voice Food Ordering Project")