import os
from dotenv import load_dotenv

load_dotenv()

def _get_env_int(name, default):
	try:
		return int(os.getenv(name, default))
	except ValueError:
		return default

MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
MAX_ITERATIONS = _get_env_int("MAX_ITERATIONS", 10)
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE_ME")
ACCESS_TOKEN_EXPIRE_MINUTES = _get_env_int("ACCESS_TOKEN_EXPIRE_MINUTES", 60)
MAX_UPLOAD_MB = _get_env_int("MAX_UPLOAD_MB", 10)
