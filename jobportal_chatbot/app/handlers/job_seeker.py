from app.schemas import Button


def job_seeker_menu():
    return {
        "reply": "What would you like to do?",
        "buttons": [
            Button(id="submit_resume", label="Submit Resume"),
            Button(id="check_status", label="Check Status"),
        ],
        "input_enabled": False,
    }


def ask_email():
    return {
        "reply": "Please enter your email address:",
        "buttons": [],
        "input_enabled": True,
    }


def confirm_submission(email: str):
    return {
        "reply": f"Thanks! Resume submission link sent to {email}",
        "buttons": [],
        "input_enabled": False,
    }