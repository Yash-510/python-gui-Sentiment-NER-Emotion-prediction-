import json
from typing import Literal
from google import genai
from google.genai import types
from pydantic import BaseModel

class _Sentiment(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    confidence: float

class _Entity(BaseModel):
    name: str
    category: str

class _NER(BaseModel):
    entities: list[_Entity]

class _Emotion(BaseModel):
    emotion: Literal["happy", "sad", "angry", "fear", "excited", "bored"]
    confidence: float

# --- Your API Class ---
class API:

    def __init__(self, api_key=None):
        self.client = genai.Client(api_key=api_key)

    def _run(self, prompt, schema):
        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=schema,
            ),
        )
        text = response.text
        if not text:
            return {}
        return json.loads(text)

    def sentiment_analysis(self, text):
        response = self._run(f"Analyze sentiment: {text}", _Sentiment)
        return response

    def ner(self, text):
        response = self._run(f"Extract named entities: {text}", _NER)
        return response

    def emotion_prediction(self, text):
        response = self._run(f"Detect primary emotion: {text}", _Emotion)
        return response
