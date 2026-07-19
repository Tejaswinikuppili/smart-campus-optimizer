import streamlit as st
import pandas as pd

from models.campus_engine import load_labs


def show_labs():

    st.title("🧪 Laboratory Management")

    labs = load_labs()

    if labs.empty:

        st.error("Laboratory database is empty.")

        return

    st.divider()

    st.subheader("🔍 Search Laboratory")

    col1, col2 = st.columns(2)

    with col1:

        search_lab = st.text_input(
            "Search by Lab Name"
        )

    with col2:

        status = st.selectbox(
            "Lab Status",
            ["All", "Available", "Occupied"]
        )

    filtered = labs.copy()

    if search_lab:

        filtered = filtered[
            filtered["Lab_Name"]
            .str.contains(
                search_lab,
                case=False,
                na=False
            )
        ]

    if status != "All":

        filtered = filtered[
            filtered["Status"] == status
        ]

    st.divider()

    st.subheader("🧪 Laboratory Details")

    if filtered.empty:

        st.warning("No laboratory found.")

        return

    lab = filtered.iloc[0]

    left, right = st.columns(2)

    with left:

        st.write(f"**Lab ID :** {lab['Lab_ID']}")
        st.write(f"**Lab Name :** {lab['Lab_Name']}")
        st.write(f"**Building :** {lab['Building']}")
        st.write(f"**Floor :** {lab['Floor']}")
        st.write(f"**Capacity :** {lab['Capacity']}")
        st.write(f"**Systems :** {lab['Systems']}")

    with right:

        st.write(f"**Projector :** {lab['Projector']}")
        st.write(f"**Internet :** {lab['Internet']}")
        st.write(f"**Lab Assistant :** {lab['Lab_Assistant']}")
        st.write(f"**Current Faculty :** {lab['Current_Faculty']}")
        st.write(f"**Current Subject :** {lab['Current_Subject']}")
        st.write(f"**Next Class :** {lab['Next_Class']}")

    st.divider()
        # ---------------- LAB STATUS ----------------

    st.subheader("🟢 Laboratory Status")

    if lab["Status"] == "Available":

        st.success(
            "✅ Laboratory is Available"
        )

    else:

        st.error(
            "🔴 Laboratory is Currently Occupied"
        )

    st.divider()

    # ---------------- LAB FACILITIES ----------------

    st.subheader("💻 Laboratory Facilities")

    f1, f2, f3 = st.columns(3)

    with f1:

        st.metric(
            "🖥 Systems",
            lab["Systems"]
        )

    with f2:

        st.metric(
            "👥 Capacity",
            lab["Capacity"]
        )

    with f3:

        st.metric(
            "📽 Projector",
            lab["Projector"]
        )

    st.write(
        f"🌐 Internet Facility : **{lab['Internet']}**"
    )

    st.write(
        f"👨‍🔧 Lab Assistant : **{lab['Lab_Assistant']}**"
    )

    st.divider()

    # ---------------- LAB INSIGHTS ----------------

    st.subheader("📊 Laboratory Insights")

    if lab["Status"] == "Available":

        st.success(
            "This laboratory is ready for the next session."
        )

    else:

        st.warning(
            "This laboratory is currently being used."
        )

    st.info(
        f"📚 Current Subject : {lab['Current_Subject']}"
    )

    st.info(
        f"👨‍🏫 Faculty Incharge : {lab['Current_Faculty']}"
    )

    st.info(
        f"⏭ Next Scheduled Class : {lab['Next_Class']}"
    )

    st.divider()
        # ---------------- LABORATORY SUMMARY ----------------

    st.subheader("📊 Laboratory Summary")

    total_labs = len(labs)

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

    total_systems = labs["Systems"].sum()

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "🧪 Total Labs",
            total_labs
        )

    with c2:

        st.metric(
            "🟢 Available",
            available_labs
        )

    with c3:

        st.metric(
            "🔴 Occupied",
            occupied_labs
        )

    with c4:

        st.metric(
            "💻 Total Systems",
            total_systems
        )

    st.divider()

    # ---------------- LAB DATABASE ----------------

    st.subheader("📋 Laboratory Database")

    st.dataframe(

        filtered,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------- DOWNLOAD REPORT ----------------

    csv = filtered.to_csv(index=False)

    st.download_button(

        label="📥 Download Laboratory Report",

        data=csv,

        file_name="laboratory_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------- QUICK FACTS ----------------

    st.subheader("📌 Quick Facts")

    if available_labs > occupied_labs:

        st.success(
            "Most laboratories are currently available."
        )

    elif occupied_labs > available_labs:

        st.warning(
            "Most laboratories are currently occupied."
        )

    else:

        st.info(
            "Laboratory availability is balanced."
        )

    if total_systems >= 400:

        st.success(
            "Campus has an excellent laboratory infrastructure."
        )

    else:

        st.info(
            "Laboratory infrastructure is operating normally."
        )

    st.divider()

    # ---------------- FOOTER ----------------

    st.markdown("---")

    st.caption(
        "🧪 Laboratory Management Module"
    )

    st.caption(
        "Smart Campus Resource Optimizer"
    )

    st.caption(
        "Powered by Python • Streamlit • Pandas"
    )