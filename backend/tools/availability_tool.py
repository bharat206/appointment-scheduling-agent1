from backend.api.calendly_integration import availability
def get_availability(date, appointment_type="consultation"):
    return availability(date=date, appointment_type=appointment_type)