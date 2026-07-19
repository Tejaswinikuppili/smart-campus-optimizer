import pandas as pd
import os
from datetime import datetime

# =====================================================
# SMART CAMPUS ERP ENGINE
# =====================================================

DATA_FOLDER = "data"

STUDENTS_FILE = os.path.join(DATA_FOLDER, "students.csv")
FACULTY_FILE = os.path.join(DATA_FOLDER, "faculty.csv")
ROOMS_FILE = os.path.join(DATA_FOLDER, "rooms.csv")
LABS_FILE = os.path.join(DATA_FOLDER, "labs.csv")
SCHEDULE_FILE = os.path.join(DATA_FOLDER, "current_schedule.csv")
NOTIFICATIONS_FILE = os.path.join(DATA_FOLDER, "notifications.csv")
BOOKINGS_FILE = os.path.join(DATA_FOLDER, "bookings.csv")
OPTIMIZED_FILE = os.path.join(DATA_FOLDER, "optimized_schedule.csv")


# =====================================================
# LOAD CSV FILES
# =====================================================

def load_students():

    try:
        return pd.read_csv(STUDENTS_FILE)

    except Exception:
        return pd.DataFrame()


def load_faculty():

    try:
        return pd.read_csv(FACULTY_FILE)

    except Exception:
        return pd.DataFrame()


def load_rooms():

    try:
        return pd.read_csv(ROOMS_FILE)

    except Exception:
        return pd.DataFrame()


def load_labs():

    try:
        return pd.read_csv(LABS_FILE)

    except Exception:
        return pd.DataFrame()


def load_schedule():

    try:
        return pd.read_csv(SCHEDULE_FILE)

    except Exception:
        return pd.DataFrame()


def load_notifications():

    try:
        return pd.read_csv(NOTIFICATIONS_FILE)

    except Exception:
        return pd.DataFrame()


def load_bookings():

    try:
        return pd.read_csv(BOOKINGS_FILE)

    except Exception:
        return pd.DataFrame()


def load_optimized_schedule():

    try:
        return pd.read_csv(OPTIMIZED_FILE)

    except Exception:
        return pd.DataFrame()


# =====================================================
# DATE & TIME
# =====================================================

def get_today():

    return datetime.now().strftime("%A")


def get_current_time():

    return datetime.now().strftime("%H:%M")


def get_current_date():

    return datetime.now().strftime("%d-%m-%Y")


# =====================================================
# TOTAL COUNTS
# =====================================================

def get_total_students():

    students = load_students()

    return len(students)


def get_total_faculty():

    faculty = load_faculty()

    return len(faculty)


def get_total_rooms():

    rooms = load_rooms()

    return len(rooms)


def get_total_labs():

    labs = load_labs()

    return len(labs)
# =====================================================
# SCHEDULE FUNCTIONS
# =====================================================

def get_today_schedule():

    schedule = load_schedule()

    if schedule.empty:
        return schedule

    if "Day" not in schedule.columns:
        return schedule

    today = get_today()

    return schedule[
        schedule["Day"].str.strip().str.lower() == today.lower()
    ]


def get_current_classes():

    schedule = get_today_schedule()

    if schedule.empty:
        return schedule

    current_time = get_current_time()

    current = schedule[
        (schedule["Start_Time"] <= current_time) &
        (schedule["End_Time"] > current_time)
    ]

    return current


# =====================================================
# ROOM STATUS
# =====================================================

def get_occupied_rooms():

    current = get_current_classes()

    if current.empty:
        return []

    if "Room" not in current.columns:
        return []

    rooms = current["Room"].dropna().unique().tolist()

    return rooms


def get_available_rooms():

    rooms = load_rooms()

    if rooms.empty:
        return []

    if "Room_No" not in rooms.columns:
        return []

    occupied = get_occupied_rooms()

    available = rooms[
        ~rooms["Room_No"].isin(occupied)
    ]

    return available


# =====================================================
# LAB STATUS
# =====================================================

def get_lab_status():

    labs = load_labs()

    if labs.empty:
        return labs

    current = get_current_classes()

    if current.empty:
        labs["Live_Status"] = "Available"
        return labs

    occupied_labs = []

    if "Lab" in current.columns:
        occupied_labs = (
            current["Lab"]
            .dropna()
            .astype(str)
            .tolist()
        )

    if "Lab_Name" in labs.columns:

        labs["Live_Status"] = labs["Lab_Name"].apply(

            lambda x:
            "Occupied"
            if str(x) in occupied_labs
            else "Available"

        )

    return labs


# =====================================================
# FACULTY STATUS
# =====================================================

def get_faculty_status():

    faculty = load_faculty()

    if faculty.empty:
        return faculty

    current = get_current_classes()

    busy = []

    if not current.empty and "Faculty" in current.columns:

        busy = current["Faculty"].tolist()

    if "Faculty_Name" in faculty.columns:

        faculty["Current_Status"] = faculty["Faculty_Name"].apply(

            lambda x:
            "Busy"
            if x in busy
            else "Available"

        )

    return faculty
# =====================================================
# NOTIFICATIONS
# =====================================================

def get_notifications():

    notifications = []

    current_classes = get_current_classes()

    if not current_classes.empty:

        notifications.append(
            f"📚 {len(current_classes)} class(es) are currently running."
        )

    occupied = get_occupied_rooms()

    notifications.append(
        f"🏫 {len(occupied)} room(s) are occupied."
    )

    available = get_available_rooms()

    notifications.append(
        f"🟢 {len(available)} room(s) are available."
    )

    notify_file = load_notifications()

    if not notify_file.empty and "Message" in notify_file.columns:

        for msg in notify_file["Message"].head(5):
            notifications.append(f"📢 {msg}")

    return notifications


# =====================================================
# RESOURCE UTILIZATION
# =====================================================

def get_resource_utilization():

    total_rooms = get_total_rooms()

    occupied = len(get_occupied_rooms())

    available = total_rooms - occupied

    utilization = 0

    if total_rooms > 0:

        utilization = round(
            (occupied / total_rooms) * 100,
            2
        )

    return {

        "total_rooms": total_rooms,
        "occupied_rooms": occupied,
        "available_rooms": available,
        "utilization": utilization

    }


# =====================================================
# DASHBOARD DATA
# =====================================================

def get_dashboard_data():

    return {

        "students": get_total_students(),

        "faculty": get_total_faculty(),

        "rooms": get_total_rooms(),

        "labs": get_total_labs(),

        "today": get_today(),

        "date": get_current_date(),

        "time": get_current_time(),

        "schedule": get_today_schedule(),

        "current_classes": get_current_classes(),

        "available_rooms": get_available_rooms(),

        "occupied_rooms": get_occupied_rooms(),

        "faculty_status": get_faculty_status(),

        "lab_status": get_lab_status(),

        "notifications": get_notifications(),

        "resource": get_resource_utilization()

    }


# =====================================================
# OPTIMIZER
# =====================================================

def get_optimized_schedule():

    return load_optimized_schedule()


# =====================================================
# BOOKING HISTORY
# =====================================================

def get_bookings():

    return load_bookings()


# =====================================================
# SEARCH STUDENT
# =====================================================

def search_student(roll_no):

    students = load_students()

    if students.empty:
        return None

    if "Roll_No" not in students.columns:
        return None

    result = students[
        students["Roll_No"] == roll_no
    ]

    if result.empty:
        return None

    return result.iloc[0]


# =====================================================
# SEARCH FACULTY
# =====================================================

def search_faculty(name):

    faculty = load_faculty()

    if faculty.empty:
        return None

    if "Faculty_Name" not in faculty.columns:
        return None

    result = faculty[
        faculty["Faculty_Name"] == name
    ]

    if result.empty:
        return None

    return result.iloc[0]


# =====================================================
# END OF SMART CAMPUS ERP ENGINE
# =====================================================