import requests
from dotenv import load_dotenv
import os

load_dotenv()

def extract_articles():
    url = os.getenv("API_URL")

    response=requests.get(url)

    response.raise_for_status()  # This throws a clear error if the request failed

    data=response.json()

    return data