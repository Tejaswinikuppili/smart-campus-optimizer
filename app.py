import streamlit as st

from login import login_page, signup_page

from pages.dashboard import show_dashboard
from pages.students import show_students
from pages.faculty import show_faculty
from pages.attendance import show_attendance
from pages.marks import show_marks
from pages.analytics import show_analytics
from pages.labs import show_labs
from pages.ai_assistant import show_ai_assistant
from pages.settings import show_settings


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Smart Campus Resource Optimizer",
    page_icon="🏫",
    layout="wide"
)

# ---------------- SESSION ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None


# ---------------- LOAD CSS ----------------

try:

    with open("style.css") as css:

        st.markdown(

            f"<style>{css.read()}</style>",

            unsafe_allow_html=True

        )

except FileNotFoundError:

    pass


# ---------------- LOGIN ----------------

if not st.session_state.logged_in:

    st.title("🏫 Smart Campus Resource Optimizer")

    tab1, tab2 = st.tabs(

        [

            "🔐 Login",

            "📝 Signup"

        ]

    )

    with tab1:

        user = login_page()

        if user:

            st.session_state.logged_in = True
            st.session_state.current_user = user

            st.rerun()

    with tab2:

        signup_page()

    st.stop()


# ---------------- HEADER ----------------

st.markdown("""
<div style="
background:linear-gradient(90deg,#2563EB,#1E40AF);
padding:18px;
border-radius:12px;
margin-bottom:20px;
">

<h1 style="color:white;text-align:center;">
🏫 Smart Campus Resource Optimizer
</h1>

<p style="color:white;text-align:center;font-size:18px;">
AI Powered Campus ERP Management System
</p>

</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("""
# 🏫 Smart Campus

### ERP Portal
""")

st.sidebar.markdown("---")

st.sidebar.success(
    f"""
### 👤 User Profile

**Name:** {st.session_state.current_user[1]}

**Role:** {st.session_state.current_user[4]}
"""
)

st.sidebar.markdown("---")

page = st.sidebar.radio(

    "🧭 Navigation Menu",

    [

        "🏠 Dashboard",

        "👨‍🎓 Students",

        "👨‍🏫 Faculty",

        "📅 Attendance",

        "📝 Marks",

        "📊 Analytics",

        "🧪 Labs",

        "🤖 AI Assistant",

        "⚙️ Settings"

    ]

)

st.sidebar.markdown("---")

if st.sidebar.button(

    "🚪 Logout",

    use_container_width=True

):

    st.session_state.logged_in = False

    st.session_state.current_user = None

    st.rerun()

st.sidebar.markdown("---")

st.sidebar.caption("🏫 Smart Campus ERP")
st.sidebar.caption("Version 1.0")
st.sidebar.caption("Powered by Streamlit")


# ---------------- PAGE ROUTING ----------------

if page == "🏠 Dashboard":

    show_dashboard(st.session_state.current_user)

elif page == "👨‍🎓 Students":

    show_students()

elif page == "👨‍🏫 Faculty":

    show_faculty()

elif page == "📅 Attendance":

    show_attendance()

elif page == "📝 Marks":

    show_marks()

elif page == "📊 Analytics":

    show_analytics()

elif page == "🧪 Labs":

    show_labs()

elif page == "🤖 AI Assistant":

    show_ai_assistant()

elif page == "⚙️ Settings":

    show_settings()


