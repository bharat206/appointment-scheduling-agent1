from backend.api.calendly_integration import book
def create_booking(body):
    return book(body)