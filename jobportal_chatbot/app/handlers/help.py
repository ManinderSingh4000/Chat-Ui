from app.schemas import Button


def facing_difficulty():
    return {
        "reply": (
            "Don't worry! While our team is resolving any issues, "
            "you're welcome to submit your resume/CV conveniently via this form."
        ),
        "buttons": [
            Button(id="main_menu", label="main menu"),
            Button(id="all_good", label="All good!")
        ],
        "input_enabled": False,
    }