import os
from dotenv import load_dotenv
load_dotenv()

class Secrets:
    EMAIL = os.getenv("APP_EMAIL")
    PASSWORD = os.getenv("APP_PASSWORD")