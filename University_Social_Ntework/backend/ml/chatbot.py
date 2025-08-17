FAQ = {
    "exam date": "Mid-sem exams usually start in September. Check your department notice board.",
    "library timing": "Library is open from 9 AM to 7 PM on working days.",
    "attendance": "Minimum 75% attendance is required as per university policy.",
    "hod": "Contact the department office for the current HOD details."
}

def reply(query: str) -> str:
    q = query.lower()
    for k, v in FAQ.items():
        if k in q:
            return v
    return "Sorry, I don't know that yet. Please contact the department office."