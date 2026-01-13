import os
from dotenv import load_dotenv

load_dotenv()

model = 'gpt-4o'
DIAL_URL = 'https://ai-proxy.lab.epam.com'
DIAL_CHAT_COMPLETIONS_ENDPOINT = DIAL_URL + '/openai/deployments/{model}/chat/completions'
API_KEY = os.getenv('dial_api', '')