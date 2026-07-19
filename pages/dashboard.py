import streamlit as st
import pandas as pd

from models.campus_engine import get_dashboard_data


def show_dashboard(user):

    dashboard = get_dashboard_data()

    students = dashboard["students"]
    faculty = dashboard["faculty"]
    rooms = dashboard["rooms"]
    labs = dashboard["labs"]

    running = dashboard["current_classes"]
    schedule = dashboard["schedule"]

    notifications = dashboard["notifications"]
    resource = dashboard["resource"]

    st.title("🏫 Smart Campus Resource Optimizer")

    st.markdown(
        f"### 👋 Welcome, **{user[1]}** ({user[4]})"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            f"📅 {dashboard['today']} | {dashboard['date']}"
        )

    with col2:

        st.info(
            f"🕒 Current Time : {dashboard['time']}"
        )

    st.divider()

    st.subheader("📊 Campus Statistics")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "👨‍🎓 Students",
            students
        )

    with c2:

        st.metric(
            "👨‍🏫 Faculty",
            faculty
        )

    with c3:

        st.metric(
            "🏫 Rooms",
            rooms
        )

    with c4:

        st.metric(
            "🧪 Labs",
            labs
        )

    st.divider()

       # ---------------- CLASSES & SCHEDULE ----------------

    left, right = st.columns(2)

    with left:

        st.subheader("📚 Current Running Classes")

        if running.empty:

            st.info(
                "No classes are running currently."
            )

        else:

            st.dataframe(

                running,

                use_container_width=True,

                hide_index=True

            )

    with right:

        st.subheader("📅 Today's Schedule")

        if schedule.empty:

            st.warning(
                "No schedule available for today."
            )

        else:

            st.dataframe(

                schedule,

                use_container_width=True,

                hide_index=True

            )

    st.divider()

    # ---------------- NOTIFICATIONS ----------------

    st.subheader("📢 Latest Notifications")

    if len(notifications) == 0:

        st.success(
            "No notifications available."
        )

    else:

        left, right = st.columns(2)

        for i, notice in enumerate(notifications[:6]):

            if i % 2 == 0:

                left.info(notice)

            else:

                right.info(notice)

    st.divider()
        # ---------------- NOTIFICATIONS ----------------

    st.subheader("📢 Latest Notifications")

    if len(notifications) == 0:

        st.success(
            "No notifications available."
        )

    else:

        for notice in notifications[:5]:

            st.info(notice)

    st.divider()

    # ---------------- RESOURCE UTILIZATION ----------------

    st.subheader("📊 Campus Resource Utilization")

    st.metric(
        "🏫 Total Rooms",
        resource["total_rooms"]
    )

    progress = int(resource["utilization"])

    if progress > 100:

        progress = 100

    if progress < 0:

        progress = 0

    st.progress(progress)

    st.write(
        f"Campus Resource Utilization : **{resource['utilization']}%**"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            f"🟢 Available Rooms : {resource['available_rooms']}"
        )

    with col2:

        st.error(
            f"🔴 Occupied Rooms : {resource['occupied_rooms']}"
        )

    st.divider()

    # ---------------- SMART INSIGHTS ----------------

    st.subheader("💡 Smart Insights")

    if running.empty:

        st.info(
            "No classes are running at this time."
        )

    else:

        st.success(
            f"{len(running)} class(es) are currently running."
        )

    if resource["utilization"] >= 80:

        st.error(
            "Campus resources are heavily utilized."
        )

    elif resource["utilization"] >= 50:

        st.warning(
            "Campus utilization is moderate."
        )

    else:

        st.success(
            "Campus has sufficient free resources."
        )

    st.divider()
        # ---------------- LABORATORY STATUS ----------------

    st.subheader("🧪 Laboratory Status")

    lab_status = dashboard["lab_status"]

    if isinstance(lab_status, pd.DataFrame):

        if lab_status.empty:

            st.info(
                "No laboratory information available."
            )

        else:

            display_columns = []

            preferred_columns = [
                "Lab_Name",
                "Current_Subject",
                "Current_Faculty",
                "Live_Status"
            ]

            for column in preferred_columns:

                if column in lab_status.columns:

                    display_columns.append(column)

            if len(display_columns) > 0:

                st.dataframe(

                    lab_status[display_columns],

                    use_container_width=True,

                    hide_index=True

                )

            else:

                st.dataframe(

                    lab_status,

                    use_container_width=True,

                    hide_index=True

                )

    else:

        st.info(
            "No laboratory information available."
        )

    st.divider()

    

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "🏫 Smart Campus Resource Optimizer"
    )

    st.caption(
        "AI Powered Campus ERP System"
    )

    st.caption(
        "Developed using Python • Streamlit • Pandas • SQLite"
    )