import pandas as pd

df = pd.read_csv("current_schedule.csv")

# Conflict 1: two sections in the same room, same day, same slot
double_bookings = df[df.duplicated(subset=["room_id", "day", "slot"], keep=False)]

# Conflict 2: section strength exceeds room capacity
overcapacity = df[df["strength"] > df["room_capacity"]]

# Conflict 3: more than 2 sections needing a lab at the same day+slot
# (only 2 physical labs exist)
lab_df = df[df["room_type"] == "lab"]
lab_slot_counts = lab_df.groupby(["day", "slot"]).size().reset_index(name="sections_in_labs")
lab_overflow = lab_slot_counts[lab_slot_counts["sections_in_labs"] > 2]

print("=== DOUBLE-BOOKED ROOMS ===")
print(double_bookings[["section", "room_id", "day", "slot"]] if len(double_bookings) else "None found")

print("\n=== OVER-CAPACITY BOOKINGS ===")
print(overcapacity[["section", "room_id", "strength", "room_capacity"]] if len(overcapacity) else "None found")

print("\n=== LAB SLOT OVERFLOW (more than 2 labs needed at once) ===")
print(lab_overflow if len(lab_overflow) else "None found")

total_conflicts = len(double_bookings) + len(overcapacity) + len(lab_overflow)
print(f"\nTotal conflicts found: {total_conflicts}")