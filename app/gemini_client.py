from google import genai
from config.setting import GEMINI_API_KEY, GEMINI_MODEL


class GeminiClient:

    def __init__(self):
        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.model = GEMINI_MODEL

    def generate_response(self, prompt):

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text

    def generate_stream(self, prompt):

        response = self.client.models.generate_content_stream(
            model=self.model,
            contents=prompt
        )

        for chunk in response:
            if chunk.text:
                yield chunk.text