import streamlit as st
import pandas as pd
import os
from datetime import datetime
from PIL import Image

# Set Streamlit page config
st.set_page_config(page_title="📸 Smart Attendance Login", layout="centered")

# --- Simple Login System ---
USERNAME = "tamil"
PASSWORD = "1234"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    st.title("🔐 Admin Login")
    user = st.text_input("Username")
    pw = st.text_input("Password", type="password")
    if st.button("Login"):
        if user == USERNAME and pw == PASSWORD:
            st.session_state.logged_in = True
            st.success("✅ Login Successful!")
        else:
            st.error("❌ Invalid username or password.")

if not st.session_state.logged_in:
    login()
    st.stop()


if not st.session_state.logged_in:
    login()
    st.stop()

# 👇👇 Add after login block 👇👇

st.set_page_config(page_title="📸 Smart Attendance Dashboard", layout="wide")
st.title("🎓 Smart Face Attendance System")
st.markdown("Built using OpenCV + Streamlit + Face Recognition")

csv_file = "attendance.csv"

# Load CSV
try:
    df = pd.read_csv(csv_file)
    df['Date'] = pd.to_datetime(df['Date'], format="%d-%m-%Y")
    st.success("✅ Attendance data loaded.")
except FileNotFoundError:
    st.warning("⚠️ No attendance file found.")
    st.stop()

# Sidebar filters
with st.sidebar:
    st.header("🔍 Filter Options")
    filter_date = st.date_input("Select Date", datetime.today())
    filter_name = st.text_input("Search Name").strip().lower()

# Apply filters
filtered_df = df.copy()
filtered_df = filtered_df[filtered_df['Date'].dt.date == filter_date]
if filter_name:
    filtered_df = filtered_df[filtered_df['Name'].str.lower().str.contains(filter_name)]

# Show data
st.subheader("📋 Attendance Records")
if not filtered_df.empty:
    for i, row in filtered_df.iterrows():
        col1, col2, col3 = st.columns([1, 2, 2])
        if os.path.exists(row['Image']):
            from PIL import Image
            img = Image.open(row['Image'])
            col1.image(img, width=80)
        else:
            col1.write("No Image")

        col2.markdown(f"**👤 {row['Name'].title()}**")
        col2.markdown(f"🕒 **{row['Time']}**")
        col2.markdown(f"📅 **{row['Date'].strftime('%d-%m-%Y')}**")
        col3.markdown("---")
else:
    st.warning("No records found.")

# Total count
st.metric("✅ Total Marked", len(filtered_df))

# Chart
if st.checkbox("📊 Show Attendance Frequency Chart"):
    freq = df['Name'].value_counts()
    st.bar_chart(freq)

st.markdown("---")
st.caption("Made by Tamil 💻")
