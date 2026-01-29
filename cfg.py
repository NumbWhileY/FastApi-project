from typing import Any
from dotenv import load_dotenv
import os

load_dotenv()

class RequestConfig:
    def __init__(self) -> None:
        self.API = os.getenv("AI_KEY")
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {"Authorization": f"Bearer {self.API}"}
        self.payload = {
                "model": "xiaomi/mimo-v2-flash:free",
                "messages": [{"role": "user", "content": None}],
            }

    def __call__(self, *args: Any, **kwds: Any) -> tuple[str,dict,dict]:
        return (self.url, self.headers, self.payload)