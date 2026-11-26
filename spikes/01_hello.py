from dotenv import load_dotenv
from groq import Groq

load_dotenv("../ai-service/.env")
client = Groq()  # reads GROQ_API_KEY automatically

reply = client.chat.completions.create(
    model="llama-3.3-70b-versatile",  # check the current name, see below
    max_tokens=300,
    messages=[{"role": "user", "content": "In two sentences, what does an investor check in a seed-stage startup?"}],
)
print(reply.choices[0].message.content)
print(reply.usage)
