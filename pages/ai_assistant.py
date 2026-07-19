import streamlit as st

from models.campus_engine import (
    load_students,
    load_faculty,
    load_labs
)


def show_ai_assistant():

    st.title("🤖 Smart Campus AI Assistant")

    st.info(
        "Ask questions about Students, Faculty and Laboratories."
    )

    students = load_students()
    faculty = load_faculty()
    labs = load_labs()

    question = st.text_input(
        "Ask your question"
    )

    if not question:

        st.markdown("""
### 💡 Example Questions

• Show student 21CSD005

• Show faculty Dr. Ramesh Kumar

• Which labs are available?

• Total students

• Highest CGPA

• Average Attendance

• Busy Faculty

• Available Labs
""")

        return

    query = question.lower()

    st.divider()

    st.subheader("🤖 AI Response")
        # ---------------- TOTAL STUDENTS ----------------

    if "total students" in query:

        st.success(
            f"👨‍🎓 Total Students : {len(students)}"
        )

    # ---------------- TOTAL FACULTY ----------------

    elif "total faculty" in query:

        st.success(
            f"👨‍🏫 Total Faculty : {len(faculty)}"
        )

    # ---------------- HIGHEST CGPA ----------------

    elif "highest cgpa" in query:

        top = students.loc[
            students["CGPA"].idxmax()
        ]

        st.success(
            f"🏆 {top['Full_Name']} has the highest CGPA of {top['CGPA']}."
        )

    # ---------------- AVERAGE ATTENDANCE ----------------

    elif "average attendance" in query:

        avg = round(
            students["Attendance"].mean(),
            2
        )

        st.success(
            f"📅 Average Attendance : {avg}%"
        )

    # ---------------- AVAILABLE LABS ----------------

    elif "available labs" in query:

        available = labs[
            labs["Status"] == "Available"
        ]

        st.success(
            f"🧪 {len(available)} laboratories are available."
        )

        st.dataframe(

            available[
                [
                    "Lab_Name",
                    "Building",
                    "Current_Faculty"
                ]
            ],

            use_container_width=True,

            hide_index=True

        )

    # ---------------- BUSY FACULTY ----------------

    elif "busy faculty" in query:

        busy = faculty[
            faculty["Availability"] == "Busy"
        ]

        st.success(
            f"👨‍🏫 {len(busy)} faculty members are busy."
        )

        st.dataframe(

            busy[
                [
                    "Faculty_Name",
                    "Department",
                    "Subject"
                ]
            ],

            use_container_width=True,

            hide_index=True

        )
            # ---------------- SEARCH STUDENT ----------------

    elif "student" in query:

        found = students[
            students["Roll_No"]
            .astype(str)
            .str.lower()
            .apply(lambda x: x in query)
        ]

        if found.empty:

            st.warning("No student found.")

        else:

            student = found.iloc[0]

            st.success("👨‍🎓 Student Found")

            st.write(f"**Name :** {student['Full_Name']}")
            st.write(f"**Roll Number :** {student['Roll_No']}")
            st.write(f"**Department :** {student['Department']}")
            st.write(f"**Attendance :** {student['Attendance']}%")
            st.write(f"**CGPA :** {student['CGPA']}")

    # ---------------- SEARCH FACULTY ----------------

    elif "faculty" in query:

        found = faculty[
            faculty["Faculty_Name"]
            .str.lower()
            .apply(lambda x: x in query)
        ]

        if found.empty:

            st.warning("No faculty found.")

        else:

            teacher = found.iloc[0]

            st.success("👨‍🏫 Faculty Found")

            st.write(f"**Faculty Name :** {teacher['Faculty_Name']}")
            st.write(f"**Department :** {teacher['Department']}")
            st.write(f"**Subject :** {teacher['Subject']}")
            st.write(f"**Cabin :** {teacher['Cabin']}")
            st.write(f"**Availability :** {teacher['Availability']}")

    # ---------------- HELP ----------------

    elif "help" in query:

        st.info("""
You can ask questions like:

• Total Students

• Total Faculty

• Highest CGPA

• Average Attendance

• Available Labs

• Busy Faculty

• Show Student 21CSD005

• Show Faculty Dr. Ramesh Kumar
""")

    # ---------------- UNKNOWN QUESTION ----------------

    else:

        st.warning(
            "Sorry, I couldn't understand your question."
        )

        st.info(
            "Type 'Help' to see the supported questions."
        )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "🤖 Smart Campus AI Assistant"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )