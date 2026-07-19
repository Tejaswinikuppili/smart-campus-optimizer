import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

rooms = (
    [{"room_id": f"CR{i}", "type": "classroom", "capacity": random.choice([40, 60, 80, 100])} for i in range(1, 9)]
    + [{"room_id": f"LAB{i}", "type": "lab", "capacity": random.choice([30, 40, 50])} for i in range(1, 5)]
)
rooms_df = pd.DataFrame(rooms)

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
slots = ["9-10", "10-11", "11-12", "1-2", "2-3", "3-4"]

sections = [f"Sec_{d}_{i}" for d, i in zip(
    np.random.choice(["CSE", "ECE", "MECH", "CIVIL", "IT"], 15), range(1, 16)
)]

bookings = []
for sec in sections:
    strength = random.choice([35, 45, 55, 65, 90])
    needs_lab = random.random() < 0.3
    for _ in range(random.randint(3, 4)):
        day = random.choice(days)
        slot = random.choice(slots)
        room_pool = rooms_df[rooms_df["type"] == ("lab" if needs_lab else "classroom")]
        room = room_pool.sample(1).iloc[0]
        bookings.append({
            "section": sec, "day": day, "slot": slot,
            "room_id": room["room_id"], "room_type": room["type"],
            "room_capacity": room["capacity"], "strength": strength
        })

bookings_df = pd.DataFrame(bookings)
rooms_df.to_csv("rooms.csv", index=False)
bookings_df.to_csv("bookings.csv", index=False)
print(rooms_df)
print(bookings_df.head(10))
print(f"\nTotal bookings generated: {len(bookings_df)}")