# Simple examples to try with curl or requests:

# 1. Check availability:
# GET http://localhost:8000/api/calendly/availability?date=2025-11-10&appointment_type=consultation

# 2. Book an appointment (POST JSON to /api/calendly/book):
# {
#   "appointment_type":"consultation",
#   "date":"2025-11-10",
#   "start_time":"09:00",
#   "patient":{"name":"John Doe","email":"john@example.com","phone":"+1-555-0100"},
#   "reason":"Annual checkup"
# }