from celery import shared_task
import time
from datetime import datetime

@shared_task
def log_signup(to_email):
    time.sleep(5)
    print(f"User signed up: {to_email}")
    return "SIGN UP SUCCESSFULLY."