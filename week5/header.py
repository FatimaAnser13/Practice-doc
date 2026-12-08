from fastapi import FastAPI, Depends, Header, HTTPException, Query, Path
from pydantic import BaseModel

app = FastAPI(title="Hospital Management API")


doctors = [
    {"id": 1, "name": "Dr. Ahsan", "specialization": "Cardiology"},
    {"id": 2, "name": "Dr. Sara", "specialization": "Dermatology"},
    {"id": 3, "name": "Dr. Ali", "specialization": "Neurology"}
]

appointments = []


def verify_staff(x_api_key: str = Header()):
    if x_api_key != "hospital123":
        raise HTTPException(
            status_code=401,
            detail="Unauthorized staff access"
        )


def pagination(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    return {"skip": skip, "limit": limit}


class Appointment(BaseModel):
    patient_name: str
    doctor_id: int
    appointment_date: str


@app.get("/doctors")
def get_doctors(
    specialization: str = Query(default=None),
    page: dict = Depends(pagination)
):

    filtered_doctors = doctors

    if specialization:
        filtered_doctors = [
            d for d in doctors
            if d["specialization"].lower() == specialization.lower()
        ]

    return filtered_doctors[
        page["skip"]:page["skip"] + page["limit"]
    ]


@app.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int = Path(gt=0)):

    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor

    raise HTTPException(
        status_code=404,
        detail="Doctor not found"
    )


@app.post("/appointments")
def book_appointment(appointment: Appointment):

    doctor_exists = any(
        d["id"] == appointment.doctor_id
        for d in doctors
    )

    if not doctor_exists:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    new_appointment = {
        "id": len(appointments) + 1,
        **appointment.model_dump()
    }

    appointments.append(new_appointment)

    return {
        "message": "Appointment booked",
        "appointment": new_appointment
    }


@app.get(
    "/appointments",
    dependencies=[Depends(verify_staff)]
)
def get_appointments(page: dict = Depends(pagination)):

    return appointments[
        page["skip"]:page["skip"] + page["limit"]
    ]