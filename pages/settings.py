import streamlit as st
from datetime import datetime


def show_settings():

    st.title("⚙️ Settings")

    st.divider()

    # ---------------- USER INFORMATION ----------------

    st.subheader("👤 User Information")

    if "current_user" in st.session_state:

        user = st.session_state.current_user

        col1, col2 = st.columns(2)

        with col1:

            st.write(f"**Username :** {user[1]}")
            st.write(f"**Role :** {user[4]}")

        with col2:

            st.write(
                f"**Login Date :** {datetime.now().strftime('%d-%m-%Y')}"
            )

            st.write(
                f"**Login Time :** {datetime.now().strftime('%H:%M')}"
            )

    st.divider()

    # ---------------- APPLICATION INFORMATION ----------------

    st.subheader("🏫 Application Information")

    st.info("Smart Campus Resource Optimizer")

    st.write("Version : 1.0")
    st.write("Framework : Streamlit")
    st.write("Language : Python")
    st.write("Database : SQLite")

    st.divider()

    # ---------------- THEME ----------------

    st.subheader("🎨 Theme")

    theme = st.selectbox(

        "Choose Theme",

        [

            "Dark",

            "Light"

        ]

    )

    if theme == "Dark":

        st.success("Dark Theme Selected")

    else:

        st.info("Light Theme Selected")

    st.divider()

    # ---------------- ABOUT PROJECT ----------------

    st.subheader("ℹ️ About Project")

    st.write("""
Smart Campus Resource Optimizer is an AI-powered Campus ERP developed
using Python, Streamlit, Pandas and SQLite.

Modules Included:

• Dashboard

• Students

• Faculty

• Attendance

• Marks

• Laboratories

• Analytics

• AI Assistant

• Settings
""")

    st.divider()

    # ---------------- DEVELOPER ----------------

    st.subheader("👨‍💻 Developer")

    st.success("Developed by Kuppili Tejaswini")

    st.write("Department : Computer Science & Data Science")

    st.write("Project : Smart Campus Resource Optimizer")

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption("🏫 Smart Campus Resource Optimizer")

    st.caption("Version 1.0")

    st.caption("Powered by Python • Streamlit • SQLite • Pandas")