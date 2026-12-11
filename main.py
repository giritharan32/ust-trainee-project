"""UST Trainee Project -- production-ready CLI."""


def greet():
    print("Welcome to UST Trainee Project")


def get_batch_info():
    return {
        "batch_name": "UST ELEVATE",
        "trainee_count": 30,
        "start_date": "December 2026"
    }


if __name__ == "__main__":
    greet()