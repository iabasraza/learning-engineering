import json
from pydantic import BaseModel, Field, ValidationError
from ai_service.llm import chat


class StartupPitch(BaseModel):
    name: str
    problem: str
    solution: str
    target_market: str
    funding_ask_usd: int | None = Field(None, description="null if not mentioned")
    team_size: int | None = None


SYSTEM = """You extract startup details from a founder's text. Reply with JSON only, matching the schema you are given. If a detail is not stated in the text, use null. Never invent facts."""

def extract_pitch(raw_text: str) -> StartupPitch:
    schema = json.dumps(StartupPitch.model_json_schema())
    messages = [{"role": "user", "content": f"Extract the pitch as JSON matching this schema:\n{schema}\n\nText:\n{raw_text}"}]
    for attempt in range(2):
        text = chat(messages, system=SYSTEM,
                    response_format={"type": "json_object"}, max_tokens=1500)
        try:
            return StartupPitch.model_validate_json(text)
        except ValidationError as e:
            # TODO 3: add the bad reply and the error to messages, then loop again
            ...
    raise ValueError("could not extract a valid pitch")


if __name__ == "__main__":
 tests = {
        "complete": "Hi, I'm building HalalBite, a halal food delivery app for Islamabad students. Students struggle to find affordable halal food late at night. We partner with local kitchens and deliver in 30 minutes. We're 3 people and looking to raise $50,000.",
        "missing_fields": "...",   # write a pitch with no funding amount or team size
        "not_a_pitch": "what's the weather today?",
    }
 
for label, text in tests.items():
        print(f"--- {label} ---")
        try:
            print(extract_pitch(text))
        except ValueError as e:
            print("FAILED:", e)