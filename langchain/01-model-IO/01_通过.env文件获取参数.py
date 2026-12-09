import os

from dotenv import load_dotenv

load_dotenv()

base_url = os.getenv("OPENAI_BASE_URL")
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL")
print("base_url:", base_url)
print("api_key:", api_key)
print("model_name:", model_name)
