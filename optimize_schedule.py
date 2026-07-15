import json
import pandas as pd
import pulp

with open("college_config.json") as f:
    config = json.load(f)

sections = [s["name"] for s in config["sections"]]
strengths = {s["name"]: s["strength"] for s in config["sections"]}
days = config["days"]
slots = config["slots"]
labs = [l["room_id"] for l in config["labs"]]
lab_cap = {l["room_id"]: l["capacity"] for l in config["labs"]}
classrooms = [c["room_id"] for c in config["classrooms"]]
class_cap = {c["room_id"]: c["capacity"] for c in config["classrooms"]}
lab_sessions_needed = config["lab_sessions_per_section_per_week"]

all_rooms = labs + classrooms
capacity = {**lab_cap, **class_cap}

prob = pulp.LpProblem("Campus_Scheduling", pulp.LpMinimize)

x = pulp.LpVariable.dicts(
    "assign",
    [(s, r, d, sl) for s in sections for r in all_rooms for d in days for sl in slots],
    cat="Binary"
)

prob += pulp.lpSum(x[s, r, d, sl] for s in sections for r in all_rooms for d in days for sl in slots)

for s in sections:
    prob += pulp.lpSum(x[s, r, d, sl] for r in labs for d in days for sl in slots) == lab_sessions_needed

for s in sections:
    prob += pulp.lpSum(x[s, r, d, sl] for r in classrooms for d in days for sl in slots) == 3

for r in all_rooms:
    for d in days:
        for sl in slots:
            prob += pulp.lpSum(x[s, r, d, sl] for s in sections) <= 1

for s in sections:
    for r in all_rooms:
        if capacity[r] < strengths[s]:
            for d in days:
                for sl in slots:
                    prob += x[s, r, d, sl] == 0

prob.solve()

results = []
for s in sections:
    for r in all_rooms:
        for d in days:
            for sl in slots:
                if x[s, r, d, sl].value() == 1:
                    results.append({
                        "section": s, "room_id": r, "day": d, "slot": sl,
                        "room_type": "lab" if r in labs else "classroom",
                        "capacity": capacity[r], "strength": strengths[s]
                    })

result_df = pd.DataFrame(results)
result_df.to_csv("optimized_schedule.csv", index=False)
print(f"Status: {pulp.LpStatus[prob.status]}")
print(result_df.sort_values(["day", "slot"]))