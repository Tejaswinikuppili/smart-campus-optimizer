import json
import random
import pandas as pd

random.seed(42)

with open("college_config.json") as f:
    config = json.load(f)

sections = config["sections"]
labs = config["labs"]
classrooms = config["classrooms"]
days = config["days"]
slots = config["slots"]
lab_sessions_needed = config["lab_sessions_per_section_per_week"]

bookings = []
for sec in sections:
    for _ in range(lab_sessions_needed):
        day = random.choice(days)
        slot = random.choice(slots)
        room = random.choice(labs)
        bookings.append({
            "section": sec["name"], "day": day, "slot": slot,
            "room_id": room["room_id"], "room_type": "lab",
            "room_capacity": room["capacity"], "strength": sec["strength"]
        })
    for _ in range(3):
        day = random.choice(days)
        slot = random.choice(slots)
        room = random.choice(classrooms)
        bookings.append({
            "section": sec["name"], "day": day, "slot": slot,
            "room_id": room["room_id"], "room_type": "classroom",
            "room_capacity": room["capacity"], "strength": sec["strength"]
        })

df = pd.DataFrame(bookings)
df.to_csv("current_schedule.csv", index=False)
print(df.head(15))
print(f"\nTotal bookings: {len(df)}")