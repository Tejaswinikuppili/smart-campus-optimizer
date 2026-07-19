import streamlit as st
import pandas as pd

from models.campus_engine import load_students


def show_marks():

    st.title("📝 Academic Performance")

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

    filtered = students.copy()

    if search_roll:

        filtered = filtered[
            filtered["Roll_No"]
            .str.contains(
                search_roll,
                case=False,
                na=False
            )
        ]

    if search_name:

        filtered = filtered[
            filtered["Full_Name"]
            .str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

    st.divider()

    st.subheader("👤 Student Academic Profile")

    if filtered.empty:

        st.warning("No student found.")

        return

    student = filtered.iloc[0]

    left, right = st.columns(2)

    with left:

        st.write(f"**Student ID :** {student['Student_ID']}")
        st.write(f"**Roll Number :** {student['Roll_No']}")
        st.write(f"**Student Name :** {student['Full_Name']}")
        st.write(f"**Department :** {student['Department']}")
        st.write(f"**Semester :** {student['Semester']}")

    with right:

        st.write(f"**Section :** {student['Section']}")
        st.write(f"**Credits :** {student['Credits']}")
        st.write(f"**Status :** {student['Status']}")
        st.write(f"**Attendance :** {student['Attendance']}%")
        st.write(f"**CGPA :** {student['CGPA']}")

    st.divider()
        # ---------------- ACADEMIC MARKS ----------------

    st.subheader("📚 Academic Marks")

    m1, m2, m3 = st.columns(3)

    with m1:

        st.metric(
            "📝 Mid-1",
            student["Mid1"]
        )

        st.metric(
            "📖 Assignment",
            student["Assignment"]
        )

    with m2:

        st.metric(
            "📝 Mid-2",
            student["Mid2"]
        )

        st.metric(
            "💻 Lab Marks",
            student["Lab_Marks"]
        )

    with m3:

        st.metric(
            "🎓 Semester Marks",
            student["Semester_Marks"]
        )

        st.metric(
            "⭐ CGPA",
            student["CGPA"]
        )

    st.divider()

    # ---------------- PERFORMANCE STATUS ----------------

    st.subheader("🏆 Academic Performance")

    cgpa = float(student["CGPA"])

    semester_marks = float(student["Semester_Marks"])

    if cgpa >= 9.0:

        st.success(
            "🌟 Outstanding Academic Performance"
        )

    elif cgpa >= 8.0:

        st.success(
            "🎉 Excellent Academic Performance"
        )

    elif cgpa >= 7.0:

        st.warning(
            "👍 Good Academic Performance"
        )

    else:

        st.error(
            "📚 Needs Improvement"
        )

    if semester_marks >= 90:

        st.success(
            "Excellent Semester Marks"
        )

    elif semester_marks >= 75:

        st.info(
            "Good Semester Performance"
        )

    else:

        st.warning(
            "Semester Marks Need Improvement"
        )

    st.divider()

    # ---------------- CGPA PROGRESS ----------------

    st.subheader("📈 CGPA Progress")

    progress = int((cgpa / 10) * 100)

    st.progress(progress)

    st.write(
        f"Current CGPA : **{cgpa} / 10**"
    )

    st.divider()
        # ---------------- ACADEMIC STATISTICS ----------------

    st.subheader("📊 Academic Statistics")

    total_students = len(students)

    average_cgpa = round(
        students["CGPA"].mean(),
        2
    )

    highest_cgpa = students["CGPA"].max()

    average_marks = round(
        students["Semester_Marks"].mean(),
        2
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "👨‍🎓 Students",
            total_students
        )

    with c2:

        st.metric(
            "⭐ Avg CGPA",
            average_cgpa
        )

    with c3:

        st.metric(
            "🏆 Highest CGPA",
            highest_cgpa
        )

    with c4:

        st.metric(
            "📝 Avg Semester Marks",
            average_marks
        )

    st.divider()

    # ---------------- TOP PERFORMER ----------------

    st.subheader("🏅 Academic Achievement")

    top_cgpa = students["CGPA"].max()

    if float(student["CGPA"]) == top_cgpa:

        st.success(
            "🎉 Congratulations! This student is one of the Top Performers."
        )

    elif float(student["CGPA"]) >= 9.0:

        st.success(
            "🌟 Excellent academic performance."
        )

    elif float(student["CGPA"]) >= 8.0:

        st.info(
            "👍 Very good academic performance."
        )

    else:

        st.warning(
            "📚 Keep working hard to improve your academic performance."
        )

    st.divider()

    # ---------------- MARKS DATABASE ----------------

    st.subheader("📋 Student Marks Database")

    marks_table = filtered[
        [
            "Roll_No",
            "Full_Name",
            "Department",
            "Mid1",
            "Mid2",
            "Assignment",
            "Lab_Marks",
            "Semester_Marks",
            "CGPA"
        ]
    ]

    st.dataframe(

        marks_table,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------- DOWNLOAD REPORT ----------------

    csv = marks_table.to_csv(index=False)

    st.download_button(

        label="📥 Download Marks Report",

        data=csv,

        file_name="marks_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "📝 Academic Performance Module"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )