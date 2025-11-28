from fastapi import FastAPI, HTTPException
from typing import List, Dict
from datetime import datetime
from db import init_db, get_conn

app = FastAPI()
init_db()


# --------------------------
# POLYMER REACTION FUNCTION
# --------------------------
def react_polymer(polymer: str):
    stack = []
    reaction_count = 0
    for c in polymer:
        if stack and c.lower() == stack[-1].lower() and c.islower() != stack[-1].islower():
            stack.pop()
            reaction_count += 1
        else:
            stack.append(c)
    return "".join(stack), reaction_count


# --------------------------
# 1) HEALTH CHECK
# --------------------------
@app.get("/health_check")
def health_check():
    return {"status": "ok"}


# --------------------------
# 2) POST /polymers
# --------------------------
@app.post("/polymers")
def add_polymers(payload: List[Dict]):
    if not isinstance(payload, list):
        raise HTTPException(400, "Payload must be a list of objects.")

    conn = get_conn()
    cur = conn.cursor()

    for entry in payload:
        ts = entry.get("timestamp")
        polymer = entry.get("polymer")

        if not ts or not polymer:
            continue  # skip invalid entries

        # Validate timestamp format
        try:
            timestamp = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        except:
            continue  # skip invalid timestamps

        # Validate polymer length
        if not (1 <= len(polymer) <= 128):
            continue

        # Insert or ignore duplicate timestamps
        cur.execute(
            "INSERT OR IGNORE INTO polymers (timestamp, polymer) VALUES (?, ?);",
            (timestamp.isoformat(), polymer)
        )

    conn.commit()
    conn.close()
    return {"status": "success"}


# --------------------------
# 3) GET /polymers
# --------------------------
@app.get("/polymers")
def get_polymers(start: str, end: str):
    try:
        start_ts = datetime.fromisoformat(start.replace("Z", "+00:00")).isoformat()
        end_ts = datetime.fromisoformat(end.replace("Z", "+00:00")).isoformat()
    except:
        raise HTTPException(400, "Invalid timestamp format.")

    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "SELECT timestamp, polymer FROM polymers WHERE timestamp BETWEEN ? AND ? ORDER BY timestamp ASC;",
        (start_ts, end_ts)
    )
    rows = cur.fetchall()
    conn.close()

    return [{"timestamp": r[0], "polymer": r[1]} for r in rows]


# --------------------------
# 4) GET /reactor
# --------------------------
@app.get("/reactor")
def run_reactor(start: str, end: str):
    try:
        start_ts = datetime.fromisoformat(start.replace("Z", "+00:00")).isoformat()
        end_ts = datetime.fromisoformat(end.replace("Z", "+00:00")).isoformat()
    except:
        raise HTTPException(400, "Invalid timestamp format.")

    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "SELECT polymer FROM polymers WHERE timestamp BETWEEN ? AND ? ORDER BY timestamp ASC;",
        (start_ts, end_ts)
    )
    rows = cur.fetchall()
    conn.close()

    combined = "".join(r[0] for r in rows)
    result, count = react_polymer(combined)

    return {
        "start_timestamp": start,
        "end_timestamp": end,
        "reaction_count": count,
        "result": result
    }
