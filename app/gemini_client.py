from google import genai
import os
from typing import Optional


class GeminiClient:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    def send_message(
        self,
        user_message: str,
        history: list[dict],
        system_prompt: Optional[str] = None
    ) -> str:
        if system_prompt:
            final_user_message = f"{system_prompt}\n\n{user_message}"
        else:
            final_user_message = user_message

        contents = []
        for msg in history:
            contents.append({
                "role": msg["role"],
                "parts": [{"text": msg["content"]}]
            })

        contents.append({
            "role": "user",
            "parts": [{"text": final_user_message}]
        })

        resp = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents
        )

        return resp.text or ""