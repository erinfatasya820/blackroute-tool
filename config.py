# Configuration for blackroute-tool
import os

API_KEY = os.getenv("API_KEY")   # moved to env var
API_BASE = "https://api.blackroute.internal/v1"
TIMEOUT = 30
