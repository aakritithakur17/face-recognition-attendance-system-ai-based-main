import random
from datetime import datetime

def generate_otp(length=6):
    return ''.join(str(random.randint(0, 9)) for _ in range(length))

def get_today_date():
    return datetime.now().strftime("%Y-%m-%d")
