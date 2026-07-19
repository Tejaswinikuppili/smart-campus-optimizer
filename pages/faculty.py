import streamlit as st
import pandas as pd

from models.campus_engine import load_faculty


def show_faculty():

    st.title("👨‍🏫 Faculty Management")

    faculty = load_faculty()

    if faculty.empty:

        st.error("Faculty database is empty.")

        return

    st.divider()

    st.subheader("🔍 Search Faculty")

    col1, col2 = st.columns(2)

    with col1:

        search_name = st.text_input(
            "Search Faculty Name"
        )

    with col2:

        departments = ["All"] + sorted(
            faculty["Department"].unique().tolist()
        )

        department = st.selectbox(
            "Department",
            departments
        )

    filtered = faculty.copy()

    if search_name:

        filtered = filtered[
            filtered["Faculty_Name"]
            .str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

    if department != "All":

        filtered = filtered[
            filtered["Department"] == department
        ]

    st.divider()

    st.subheader("👤 Faculty Profile")

    if filtered.empty:

        st.warning("No faculty found.")

        return

    selected = filtered.iloc[0]

    today_classes = selected["Today's_Classes"]

    left, right = st.columns(2)

    with left:

        st.write(
            f"**Faculty ID :** {selected['Faculty_ID']}"
        )

        st.write(
            f"**Faculty Name :** {selected['Faculty_Name']}"
        )

        st.write(
            f"**Department :** {selected['Department']}"
        )

        st.write(
            f"**Designation :** {selected['Designation']}"
        )

        st.write(
            f"**Qualification :** {selected['Qualification']}"
        )

        st.write(
            f"**Experience :** {selected['Experience']}"
        )

    with right:

        st.write(
            f"**Subject :** {selected['Subject']}"
        )

        st.write(
            f"**Email :** {selected['Email']}"
        )

        st.write(
            f"**Phone :** {selected['Phone']}"
        )

        st.write(
            f"**Cabin :** {selected['Cabin']}"
        )

        st.write(
            f"**Classes Today :** {today_classes}"
        )

        st.write(
            f"**Workload :** {selected['Workload']}"
        )

    st.divider()
        # ---------------- TEACHING DETAILS ----------------

    st.subheader("📚 Teaching Details")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📖 Subject",
            selected["Subject"]
        )

    with col2:

        st.metric(
            "📅 Classes Today",
            today_classes
        )

    with col3:

        st.metric(
            "💼 Workload",
            selected["Workload"]
        )

    st.divider()

    # ---------------- FACULTY STATUS ----------------

    st.subheader("🟢 Faculty Status")

    if selected["Availability"] == "Available":

        st.success(
            "✅ Faculty is Available"
        )

    else:

        st.error(
            "🔴 Faculty is Busy"
        )

    st.divider()

    # ---------------- FACULTY INSIGHTS ----------------

    st.subheader("📊 Faculty Insights")

    classes = int(today_classes)

    experience = int(
        str(selected["Experience"]).split()[0]
    )

    insight1, insight2 = st.columns(2)

    with insight1:

        if classes >= 4:

            st.warning(
                "High teaching workload today."
            )

        else:

            st.success(
                "Teaching workload is balanced."
            )

    with insight2:

        if experience >= 15:

            st.success(
                "Senior Faculty Member"
            )

        elif experience >= 8:

            st.info(
                "Experienced Faculty Member"
            )

        else:

            st.info(
                "Early Career Faculty Member"
            )

    st.divider()
        # ---------------- FACULTY SUMMARY ----------------

    st.subheader("📊 Faculty Summary")

    total_faculty = len(faculty)

    available = len(
        faculty[
            faculty["Availability"] == "Available"
        ]
    )

    busy = len(
        faculty[
            faculty["Availability"] == "Busy"
        ]
    )

    avg_classes = round(
        faculty["Today's_Classes"].mean(),
        1
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "👨‍🏫 Total Faculty",
            total_faculty
        )

    with c2:

        st.metric(
            "🟢 Available",
            available
        )

    with c3:

        st.metric(
            "🔴 Busy",
            busy
        )

    with c4:

        st.metric(
            "📚 Avg Classes",
            avg_classes
        )

    st.divider()

    # ---------------- FACULTY DATABASE ----------------

    st.subheader("📋 Faculty Database")

    display_columns = [

        "Faculty_ID",

        "Faculty_Name",

        "Department",

        "Designation",

        "Subject",

        "Today's_Classes",

        "Availability"

    ]

    st.dataframe(

        filtered[display_columns],

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------- DOWNLOAD REPORT ----------------

    csv = filtered.to_csv(index=False)

    st.download_button(

        label="📥 Download Faculty Report",

        data=csv,

        file_name="faculty_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "👨‍🏫 Faculty Management Module"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )