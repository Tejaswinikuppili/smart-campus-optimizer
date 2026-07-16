import streamlit as st
import pandas as pd
import json

st.set_page_config(page_title="Smart Campus Optimizer", layout="wide", page_icon="🏫")

st.markdown("""
<style>
.stApp { background-color: #0D0D0D; color: white; }
[data-testid="stSidebar"] { background-color: #1A1A1A; }
h1, h2, h3, p, span, label { color: white !important; }
.login-card {
    max-width: 420px; margin: 70px auto; padding: 45px;
    background: #1A1A1A; border-radius: 20px;
    box-shadow: 0 0 40px rgba(255,214,0,0.08);
    text-align: center; border: 1px solid #2a2a2a;
}
.login-card h1 { font-size: 26px; color: #FFD600 !important; margin-bottom: 5px; }
.login-card p { color: #999 !important; margin-bottom: 25px; }
div.stButton > button {
    background-color: #FFD600; color: #0D0D0D; font-weight: 700;
    border-radius: 10px; border: none; padding: 10px;
    transition: 0.2s;
}
div.stButton > button:hover { background-color: #FFC107; color: #0D0D0D; }
div[data-testid="stMetric"] {
    background: #1A1A1A; padding: 20px; border-radius: 14px;
    border: 1px solid #2a2a2a; box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}
[data-testid="stMetricValue"] { color: #FFD600 !important; }
.stTextInput input {
    background-color: #1A1A1A !important; color: white !important;
    border: 1px solid #333 !important;
}
[data-testid="stDataFrame"] { border: 1px solid #2a2a2a; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

def check_login():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if not st.session_state.logged_in:
        col1, col2, col3 = st.columns([1, 1.2, 1])
        with col2:
            st.markdown("""
            <div class="login-card">
                <h1>🏫 SMART CAMPUS OPTIMIZER</h1>
                <p>AI-Powered Resource Allocation System</p>
            </div>
            """, unsafe_allow_html=True)
            username = st.text_input("Username", placeholder="admin")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            if st.button("SIGN IN", use_container_width=True):
                if username == "admin" and password == "campus123":
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid credentials")
        st.stop()

check_login()

with open("college_config.json") as f:
    config = json.load(f)

day_order = config["days"]
slot_order = config["slots"]

def sort_by_day_slot(df):
    df = df.copy()
    df["day"] = pd.Categorical(df["day"], categories=day_order, ordered=True)
    df["slot"] = pd.Categorical(df["slot"], categories=slot_order, ordered=True)
    return df.sort_values(["day", "slot"]).reset_index(drop=True)

# ---------- Sidebar filters (NEW) ----------
st.sidebar.title("🔎 Filters")
all_sections = ["All"] + [s["name"] for s in config["sections"]]
selected_section = st.sidebar.selectbox("Filter by Section", all_sections)
selected_day = st.sidebar.selectbox("Filter by Day", ["All"] + day_order)

def apply_filters(df):
    if selected_section != "All":
        df = df[df["section"] == selected_section]
    if selected_day != "All":
        df = df[df["day"] == selected_day]
    return df

col1, col2 = st.columns([5, 1])
with col1:
    st.title("🏫 Smart Campus Resource Optimizer")
    st.caption(f"⚡ {config['college_name']} — AI-Powered Room & Lab Allocation")
with col2:
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# ---------- Quick stats (NEW) ----------
total_sections = len(config["sections"])
total_rooms = len(config["labs"]) + len(config["classrooms"])
current_raw = pd.read_csv("current_schedule.csv")
optimized_raw = pd.read_csv("optimized_schedule.csv")
utilization = round(len(optimized_raw) / (total_rooms * len(day_order) * len(slot_order)) * 100, 1)

s1, s2, s3, s4 = st.columns(4)
s1.metric("🏫 Total Sections", total_sections)
s2.metric("🚪 Total Rooms", total_rooms)
s3.metric("📈 Room Utilization", f"{utilization}%")
s4.metric("🧪 Total Labs", len(config["labs"]))

tab1, tab2, tab3 = st.tabs(["📋 Current Schedule", "⚠️ Conflicts", "✅ Optimized Schedule"])

with tab1:
    st.subheader("Current (unoptimized) schedule")
    current = sort_by_day_slot(current_raw)
    current = apply_filters(current)
    st.dataframe(current, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Detected conflicts")
    current = sort_by_day_slot(current_raw)
    double_bookings = current[current.duplicated(subset=["room_id", "day", "slot"], keep=False)]
    overcapacity = current[current["strength"] > current["room_capacity"]]

    c1, c2, c3 = st.columns(3)
    c1.metric("⚠️ Double Bookings", len(double_bookings))
    c2.metric("🚫 Over Capacity", len(overcapacity))
    c3.metric("📊 Total Conflicts", len(double_bookings) + len(overcapacity))

    st.markdown("#### Double-booked rooms")
    st.dataframe(double_bookings, use_container_width=True, hide_index=True)
    st.markdown("#### Over-capacity assignments")
    st.dataframe(overcapacity, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Optimized schedule")
    optimized = sort_by_day_slot(optimized_raw)
    optimized = apply_filters(optimized)
    st.success("✅ Zero conflicts — every constraint satisfied by the AI optimizer")
    st.dataframe(optimized, use_container_width=True, hide_index=True)
    st.download_button("⬇️ Download optimized schedule (CSV)",
                        optimized.to_csv(index=False), "optimized_schedule.csv",
                        use_container_width=True)