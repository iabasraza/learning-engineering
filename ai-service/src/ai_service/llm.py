from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
client = Groq()
MODEL = "openai/gpt-oss-120b"  # check the Groq console for a current name


def chat(messages: list[dict], system: str | None = None, **kwargs) -> str:
    """Send messages, return the reply text."""
    full_messages = []
    if system:
        full_messages.append({"role": "system", "content": system})
    full_messages.extend(messages)

    reply = client.chat.completions.create(
        model=MODEL,
        messages=full_messages,
        **kwargs,
    )
    return reply.choices[0].message.content