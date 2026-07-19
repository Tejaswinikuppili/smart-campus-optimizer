import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from models.campus_engine import (
    load_students,
    load_faculty,
    load_labs
)


def show_analytics():

    st.title("📊 Campus Analytics Dashboard")

    students = load_students()
    faculty = load_faculty()
    labs = load_labs()

    st.divider()

    st.subheader("📈 ERP Summary")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "👨‍🎓 Students",
            len(students)
        )

    with c2:

        st.metric(
            "👨‍🏫 Faculty",
            len(faculty)
        )

    with c3:

        st.metric(
            "🧪 Laboratories",
            len(labs)
        )

    st.divider()

    st.subheader("👨‍🎓 Department Wise Students")

    dept = students["Department"].value_counts()

    fig, ax = plt.subplots()

    ax.bar(
        dept.index,
        dept.values
    )

    ax.set_xlabel("Department")
    ax.set_ylabel("Students")

    st.pyplot(fig)

    st.divider()
        # ---------------- ATTENDANCE ANALYSIS ----------------

    st.subheader("📅 Attendance Analysis")

    average_attendance = students["Attendance"].mean()

    highest_attendance = students["Attendance"].max()

    lowest_attendance = students["Attendance"].min()

    a1, a2, a3 = st.columns(3)

    with a1:

        st.metric(
            "Average Attendance",
            f"{average_attendance:.2f}%"
        )

    with a2:

        st.metric(
            "Highest Attendance",
            f"{highest_attendance}%"
        )

    with a3:

        st.metric(
            "Lowest Attendance",
            f"{lowest_attendance}%"
        )

    fig, ax = plt.subplots()

    ax.hist(
        students["Attendance"],
        bins=5
    )

    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Number of Students")
    ax.set_title("Attendance Distribution")

    st.pyplot(fig)

    st.divider()

    # ---------------- CGPA ANALYSIS ----------------

    st.subheader("⭐ CGPA Analysis")

    average_cgpa = students["CGPA"].mean()

    highest_cgpa = students["CGPA"].max()

    lowest_cgpa = students["CGPA"].min()

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Average CGPA",
            round(average_cgpa, 2)
        )

    with c2:

        st.metric(
            "Highest CGPA",
            highest_cgpa
        )

    with c3:

        st.metric(
            "Lowest CGPA",
            lowest_cgpa
        )

    fig, ax = plt.subplots()

    ax.bar(

        students["Full_Name"],

        students["CGPA"]

    )

    ax.set_xlabel("Students")

    ax.set_ylabel("CGPA")

    ax.set_title("Student CGPA Comparison")

    plt.xticks(rotation=45, ha="right")

    st.pyplot(fig)

    st.divider()
        # ---------------- FACULTY AVAILABILITY ----------------

    st.subheader("👨‍🏫 Faculty Availability")

    faculty_status = faculty["Availability"].value_counts()

    fig, ax = plt.subplots()

    ax.pie(

        faculty_status.values,

        labels=faculty_status.index,

        autopct="%1.1f%%",

        startangle=90

    )

    ax.set_title("Faculty Availability")

    st.pyplot(fig)

    st.divider()

    # ---------------- LAB STATUS ----------------

    st.subheader("🧪 Laboratory Status")

    lab_status = labs["Status"].value_counts()

    fig, ax = plt.subplots()

    ax.bar(

        lab_status.index,

        lab_status.values

    )

    ax.set_xlabel("Status")

    ax.set_ylabel("Number of Labs")

    ax.set_title("Laboratory Availability")

    st.pyplot(fig)

    st.divider()

    # ---------------- ERP INSIGHTS ----------------

    st.subheader("💡 ERP Insights")

    if average_attendance >= 90:

        st.success(
            "Excellent overall student attendance across the campus."
        )

    elif average_attendance >= 75:

        st.info(
            "Overall attendance is satisfactory."
        )

    else:

        st.warning(
            "Campus attendance needs improvement."
        )

    if average_cgpa >= 8.5:

        st.success(
            "Students are performing very well academically."
        )

    elif average_cgpa >= 7.5:

        st.info(
            "Academic performance is good."
        )

    else:

        st.warning(
            "Academic performance needs improvement."
        )

    available_labs = len(
        labs[
            labs["Status"] == "Available"
        ]
    )

    occupied_labs = len(
        labs[
            labs["Status"] == "Occupied"
        ]
    )

    st.write(
        f"🟢 Available Laboratories : **{available_labs}**"
    )

    st.write(
        f"🔴 Occupied Laboratories : **{occupied_labs}**"
    )

    st.write(
        f"👨‍🏫 Available Faculty : **{len(faculty[faculty['Availability'] == 'Available'])}**"
    )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "📊 Campus Analytics Dashboard"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas • Matplotlib"
    )