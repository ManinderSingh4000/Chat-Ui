from app.schemas import Button


def employer_menu():
    return {
        "reply": "Employer options:",
        "buttons": [
            Button(id="post_job", label="Post a Job"),
            Button(id="search_candidates", label="Search Candidates"),
            Button(id="main_menu", label="Back to Main Menu"),
        ],
        "input_enabled": False,
    }


def ask_job_title():
    return {
        "reply": "Please enter the job title:",
        "buttons": [],
        "input_enabled": True,
    }


def confirm_job_post(title: str):
    return {
        "reply": f"Job '{title}' created successfully (demo mode).",
        "buttons": [
            Button(id="main_menu", label="Back to Main Menu")
        ],
        "input_enabled": False,
    }


def ask_skill_keyword():
    return {
        "reply": "Enter skill keyword to search candidates:",
        "buttons": [],
        "input_enabled": True,
    }


def show_search_results(skill: str):
    return {
        "reply": f"Showing candidates for skill: {skill} (demo results).",
        "buttons": [
            Button(id="main_menu", label="Back to Main Menu")
        ],
        "input_enabled": False,
    }