import streamlit as st
from datetime import date

# ---------- 1. Page Setup ----------
st.set_page_config(
    page_title="Smart Campus",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Smart Campus")
st.caption("One Campus, One App, Endless Possibilities!")

# ---------- 2. Memory (Session State) ----------
if "entries" not in st.session_state:
    st.session_state.entries = []

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.header("🎓 Smart Campus")
    st.write("Your digital college companion.")

    student_name = st.text_input(
        "Enter your name",
        placeholder="Your name"
    )

    page = st.selectbox(
        "Choose a section",
        [
            "Home",
            "Campus Notices",
            "Timetable",
            "Assignments",
            "Events",
            "Lost and Found",
            "Facilities",
            "Student Feedback"
        ]
    )

    st.divider()
    st.write("Developed using Python and Streamlit")

# ---------- 4. Title and Navigation ----------
if page == "Home":

    st.header("🏫 Welcome to Smart Campus!")

    if student_name:
        st.subheader(f"Hello, {student_name}!")

    st.write(
        "Manage your college activities easily "
        "with our Smart Campus application."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Updates", len(st.session_state.entries))
    col2.metric("Campus Services", 6)
    col3.metric("Platform", "Online")

    st.subheader("✨ What can you do?")
    st.write("📢 View college announcements")
    st.write("📚 Check your class timetable")
    st.write("📝 Manage assignment reminders")
    st.write("🎉 Explore college events")
    st.write("🔍 Report lost and found items")
    st.write("💬 Share student feedback")

# ---------- 5. Inputs ----------
elif page == "Campus Notices":
    st.header("📢 Campus Notices")

    st.info("Check the latest campus updates below.")

elif page == "Timetable":
    st.header("📚 Class Timetable")

    timetable = {
        "Day": ["Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday"],
        "Period 1": ["Python", "Maths", "Physics",
                     "Chemistry", "English"],
        "Period 2": ["Maths", "Python", "English",
                     "Physics", "Chemistry"],
        "Period 3": ["Physics", "English", "Python",
                     "Maths", "Python"]
    }

    st.table(timetable)

elif page == "Assignments":
    st.header("📝 Assignment Manager")

elif page == "Events":
    st.header("🎉 College Events")

elif page == "Lost and Found":
    st.header("🔍 Lost and Found")

elif page == "Facilities":
    st.header("🏫 Campus Facilities")

    facilities = [
        "📚 Library",
        "💻 Computer Laboratory",
        "🏀 Sports Ground",
        "☕ College Canteen",
        "🚌 Transport Facility",
        "🏥 First Aid Room"
    ]

    for facility in facilities:
        st.write(facility)

elif page == "Student Feedback":
    st.header("💬 Student Feedback")

# ---------- 6. Action and Logic ----------
if page in [
    "Campus Notices",
    "Assignments",
    "Events",
    "Lost and Found",
    "Student Feedback"
]:

    category = page

    if page == "Student Feedback":
        title = "Student Feedback"
        details = st.text_area("Write your feedback")

    else:
        title = st.text_input("Enter title")
        details = st.text_area("Enter details")

    if st.button("Add / Submit"):
        if details.strip():
            st.session_state.entries.append({
                "category": category,
                "title": title if title else category,
                "details": details,
                "date": str(date.today())
            })

            st.success("Successfully added!")
        else:
            st.warning("Please enter the details first.")

# ---------- 7. Output ----------
if page in [
    "Campus Notices",
    "Assignments",
    "Events",
    "Lost and Found",
    "Student Feedback"
]:

    st.subheader("📋 Submitted Information")

    filtered_entries = [
        item for item in st.session_state.entries
        if item["category"] == page
    ]

    if filtered_entries:
        for number, item in enumerate(
            reversed(filtered_entries), start=1
        ):
            with st.container(border=True):
                st.subheader(f"{number}. {item['title']}")
                st.write(item["details"])
                st.caption(
                    f"Category: {item['category']} | "
                    f"Date: {item['date']}"
                )
    else:
        st.info("No information added yet.")
