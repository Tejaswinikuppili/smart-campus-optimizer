import streamlit as st
import pandas as pd

from models.campus_engine import load_students


def show_attendance():

    st.title("📅 Attendance Management")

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

    st.subheader("👤 Student Details")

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
        st.write(f"**Year :** {student['Year']}")

    with right:

        st.write(f"**Semester :** {student['Semester']}")
        st.write(f"**Section :** {student['Section']}")
        st.write(f"**Email :** {student['Email']}")
        st.write(f"**Phone :** {student['Phone']}")
        st.write(f"**Status :** {student['Status']}")

    st.divider()
        # ---------------- ATTENDANCE DETAILS ----------------

    st.subheader("📊 Attendance Details")

    attendance = float(student["Attendance"])

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "Attendance Percentage",
            f"{attendance}%"
        )

    with c2:

        if attendance >= 90:

            st.metric(
                "Status",
                "Excellent"
            )

        elif attendance >= 75:

            st.metric(
                "Status",
                "Good"
            )

        else:

            st.metric(
                "Status",
                "Low"
            )

    st.progress(
        min(int(attendance), 100)
    )

    st.divider()

    # ---------------- ATTENDANCE INSIGHTS ----------------

    st.subheader("💡 Attendance Insights")

    if attendance >= 90:

        st.success(
            "Excellent attendance. Keep up the great work!"
        )

    elif attendance >= 75:

        st.warning(
            "Attendance is satisfactory. Maintain consistency."
        )

    else:

        st.error(
            "Attendance is below the required level. Improve your attendance."
        )

    required = 75

    if attendance >= required:

        st.success(
            "Eligible to appear for semester examinations."
        )

    else:

        shortage = required - attendance

        st.error(
            f"Attendance shortage: {shortage:.1f}%"
        )

    st.divider()

    # ---------------- ATTENDANCE SUMMARY ----------------

    st.subheader("📈 Attendance Summary")

    avg_attendance = round(
        students["Attendance"].mean(),
        2
    )

    highest_attendance = students["Attendance"].max()

    lowest_attendance = students["Attendance"].min()

    s1, s2, s3 = st.columns(3)

    with s1:

        st.metric(
            "Average Attendance",
            f"{avg_attendance}%"
        )

    with s2:

        st.metric(
            "Highest Attendance",
            f"{highest_attendance}%"
        )

    with s3:

        st.metric(
            "Lowest Attendance",
            f"{lowest_attendance}%"
        )

    st.divider()
        # ---------------- ATTENDANCE DATABASE ----------------

    st.subheader("📋 Student Attendance Records")

    attendance_table = filtered[
        [
            "Student_ID",
            "Roll_No",
            "Full_Name",
            "Department",
            "Attendance",
            "Status"
        ]
    ]

    st.dataframe(

        attendance_table,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------- STUDENT STATISTICS ----------------

    st.subheader("📊 Attendance Statistics")

    total_students = len(students)

    excellent = len(
        students[
            students["Attendance"] >= 90
        ]
    )

    good = len(
        students[
            (students["Attendance"] >= 75) &
            (students["Attendance"] < 90)
        ]
    )

    low = len(
        students[
            students["Attendance"] < 75
        ]
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "👨‍🎓 Total Students",
            total_students
        )

    with c2:

        st.metric(
            "🟢 Excellent",
            excellent
        )

    with c3:

        st.metric(
            "🟡 Good",
            good
        )

    with c4:

        st.metric(
            "🔴 Low",
            low
        )

    st.divider()

    # ---------------- DOWNLOAD REPORT ----------------

    csv = attendance_table.to_csv(index=False)

    st.download_button(

        label="📥 Download Attendance Report",

        data=csv,

        file_name="attendance_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "📅 Attendance Management Module"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )