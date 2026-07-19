import streamlit as st
import pandas as pd

from models.campus_engine import load_students


def show_students():

    st.title("👨‍🎓 Student Management")

    students = load_students()

    if students.empty:

        st.error("Student database is empty.")

        return

    st.divider()

    st.subheader("🔍 Search Student")

    col1, col2 = st.columns(2)

    with col1:

        search_roll = st.text_input(
            "Search by Roll Number"
        )

    with col2:

        search_name = st.text_input(
            "Search by Student Name"
        )

    filtered_students = students.copy()

    if search_roll:

        filtered_students = filtered_students[
            filtered_students["Roll_No"]
            .str.contains(
                search_roll,
                case=False,
                na=False
            )
        ]

    if search_name:

        filtered_students = filtered_students[
            filtered_students["Full_Name"]
            .str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

    st.divider()

    st.subheader("👤 Student Profile")

    if filtered_students.empty:

        st.warning("No student found.")

        return

    selected_student = filtered_students.iloc[0]

    left, right = st.columns(2)

    with left:

        st.write(
            f"**Student ID :** {selected_student['Student_ID']}"
        )

        st.write(
            f"**Roll Number :** {selected_student['Roll_No']}"
        )

        st.write(
            f"**Full Name :** {selected_student['Full_Name']}"
        )

        st.write(
            f"**Department :** {selected_student['Department']}"
        )

        st.write(
            f"**Year :** {selected_student['Year']}"
        )

        st.write(
            f"**Semester :** {selected_student['Semester']}"
        )

    with right:

        st.write(
            f"**Section :** {selected_student['Section']}"
        )

        st.write(
            f"**Gender :** {selected_student['Gender']}"
        )

        st.write(
            f"**Email :** {selected_student['Email']}"
        )

        st.write(
            f"**Phone :** {selected_student['Phone']}"
        )

        st.write(
            f"**Credits :** {selected_student['Credits']}"
        )

        st.write(
            f"**Status :** {selected_student['Status']}"
        )

    st.divider()
        # ---------------- ACADEMIC PERFORMANCE ----------------

    st.subheader("📚 Academic Performance")

    a1, a2, a3 = st.columns(3)

    with a1:

        st.metric(
            "📝 Mid-1",
            selected_student["Mid1"]
        )

        st.metric(
            "📖 Assignment",
            selected_student["Assignment"]
        )

    with a2:

        st.metric(
            "📝 Mid-2",
            selected_student["Mid2"]
        )

        st.metric(
            "💻 Lab Marks",
            selected_student["Lab_Marks"]
        )

    with a3:

        st.metric(
            "🎓 Semester",
            selected_student["Semester_Marks"]
        )

        st.metric(
            "⭐ CGPA",
            selected_student["CGPA"]
        )

    st.divider()

    # ---------------- ATTENDANCE ----------------

    st.subheader("📅 Attendance")

    attendance = float(selected_student["Attendance"])

    st.metric(
        "Attendance Percentage",
        f"{attendance}%"
    )

    st.progress(
        min(int(attendance), 100)
    )

    if attendance >= 90:

        st.success(
            "Excellent Attendance ✅"
        )

    elif attendance >= 75:

        st.warning(
            "Good Attendance 👍"
        )

    else:

        st.error(
            "Low Attendance ⚠️"
        )

    st.divider()

    # ---------------- PERFORMANCE STATUS ----------------

    st.subheader("📈 Performance Status")

    cgpa = float(selected_student["CGPA"])

    if cgpa >= 9.0:

        st.success(
            "🏆 Outstanding Performance"
        )

    elif cgpa >= 8.0:

        st.success(
            "⭐ Excellent Performance"
        )

    elif cgpa >= 7.0:

        st.warning(
            "👍 Good Performance"
        )

    else:

        st.error(
            "📚 Needs Improvement"
        )

    st.divider()    # ---------------- STUDENT SUMMARY ----------------

    st.subheader("📊 Student Summary")

    total_students = len(students)

    active_students = len(
        students[
            students["Status"] == "Active"
        ]
    )

    average_cgpa = round(
        students["CGPA"].mean(),
        2
    )

    average_attendance = round(
        students["Attendance"].mean(),
        2
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "👨‍🎓 Total Students",
            total_students
        )

    with c2:

        st.metric(
            "✅ Active Students",
            active_students
        )

    with c3:

        st.metric(
            "⭐ Average CGPA",
            average_cgpa
        )

    with c4:

        st.metric(
            "📅 Avg Attendance",
            f"{average_attendance}%"
        )

    st.divider()

    # ---------------- STUDENT DATABASE ----------------

    st.subheader("📋 Student Database")

    st.dataframe(

        filtered_students,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------- DOWNLOAD OPTION ----------------

    csv = filtered_students.to_csv(index=False)

    st.download_button(

        label="📥 Download Student Report",

        data=csv,

        file_name="student_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "👨‍🎓 Student Management Module"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )
