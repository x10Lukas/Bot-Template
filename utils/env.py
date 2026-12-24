import os

from dotenv import load_dotenv

load_dotenv()

ERROR_WEBHOOK_URL = os.getenv("ERROR_WEBHOOK_URL")
