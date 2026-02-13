import os
import time
from groq import Groq
from app import config

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(prompt, max_retries=2):
    last_error = None
    for attempt in range(max_retries + 1):
        try:
            res = client.chat.completions.create(
                model=config.MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            return res.choices[0].message.content
        except Exception as exc:
            last_error = exc
            if attempt < max_retries:
                time.sleep(1 + attempt)
    raise last_error
