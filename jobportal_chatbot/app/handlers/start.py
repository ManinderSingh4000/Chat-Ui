from app.schemas import Button


def main_menu():
    return {
        "reply": "How can I help you today?",
        "buttons": [
            Button(id="job_seeker", label="I'm a job seeker"),
            Button(id="employer", label="I'm an employer"),
            Button(id="scam", label="I got scammed"),
            Button(id="other_help", label="I need other help"),
            Button(id="facing_difficulty", label="facing difficulties while applying for a job"),

        ],
        "input_enabled": False,
    }