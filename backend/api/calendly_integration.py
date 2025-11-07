from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime, timedelta, time as dtime
import json, os

router = APIRouter()

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SCHEDULE_FILE = os.path.join(DATA_PATH, "doctor_schedule.json")

def load_schedule():
    with open(SCHEDULE_FILE) as f:
        return json.load(f)

def time_to_minutes(t):
    h,m = map(int, t.split(":"))
    return h*60 + m

@router.get("/availability")
def availability(date: str = Query(..., description="YYYY-MM-DD"), appointment_type: str = Query("consultation")):
    # durations in minutes
    durations = {"consultation":30, "followup":15, "physical":45, "specialist":60}
    if appointment_type not in durations:
        raise HTTPException(status_code=400, detail="Unknown appointment_type")
    duration = durations[appointment_type]
    schedule = load_schedule()
    # naive: generate slots between working hours and exclude existing appts
    weekday = datetime.fromisoformat(date).strftime("%a").lower()[:3]
    wh = schedule["working_hours"].get(weekday, None)
    if not wh:
        return {"date":date, "available_slots": []}
    start = time_to_minutes(wh[0])
    end = time_to_minutes(wh[1])
    # build occupied ranges
    occupied = []
    for a in schedule.get("appointments", []):
        if a["date"] == date:
            occupied.append((time_to_minutes(a["start_time"]), time_to_minutes(a["end_time"])))
    slots = []
    t = start
    while t + duration <= end:
        s = t
        e = t + duration
        # check overlap
        overlap = any(not (e <= o[0] or s >= o[1]) for o in occupied)
        slots.append({"start_time": f"{s//60:02d}:{s%60:02d}", "end_time": f"{e//60:02d}:{e%60:02d}", "available": not overlap})
        t += duration  # move by duration (simple)
    return {"date":date, "available_slots": slots}

class Patient(BaseModel):
    name: str
    email: str = None
    phone: str = None

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient
    reason: str = None

@router.post("/book")
def book(req: BookingRequest):
    schedule = load_schedule()
    # check conflicts simplistic
    for a in schedule.get("appointments", []):
        if a["date"] == req.date and a["start_time"] == req.start_time:
            raise HTTPException(status_code=400, detail="Slot already booked")
    # create booking id
    booking_id = f"APPT-{req.date.replace('-','')}-{req.start_time.replace(':','')}".upper()
    confirmation = {"booking_id": booking_id, "status":"confirmed", "confirmation_code":"MOCK123", "details": req.dict()}
    # append to file (mock persistence)
    schedule.setdefault("appointments", []).append({
        "date": req.date,
        "start_time": req.start_time,
        "end_time": req.start_time,  # simplified
        "appointment_type": req.appointment_type,
        "patient": {"name": req.patient.name, "email": req.patient.email, "phone": req.patient.phone},
        "reason": req.reason
    })
    with open(SCHEDULE_FILE, "w") as f:
        json.dump(schedule, f, indent=2)
    return confirmation