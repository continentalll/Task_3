import random
import string


def generate_random_email() -> str:
    local = "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{local}@example.com"


def generate_random_password(length: int = 10) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


def generate_random_name() -> str:
    return f"User_{''.join(random.choices(string.ascii_lowercase, k=8))}"