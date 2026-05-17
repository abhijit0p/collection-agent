# db.py
STUDENTS_DATA = [
    {"id": "S101", "name": "Rahul", "amount": "₹15,000", "due_date": "Jan 20th", "phone": "+919876543210"},
    {"id": "S102", "name": "Priya", "amount": "₹8,500", "due_date": "Feb 1st", "phone": "+919123456789"},
    {"id": "S103", "name": "Abhijit", "amount": "₹500", "due_date": "Jan 18th", "phone": "+919999999999"}
]

def get_student(student_id):
    return next((s for s in STUDENTS_DATA if s["id"] == student_id), None)