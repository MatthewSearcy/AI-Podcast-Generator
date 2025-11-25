from pathlib import Path
import requests
import toml

CONFIG = toml.load(Path("config.toml"))

def build_prompt(topic: str) -> str:
    """
    Build the user-facing prompt for the model to write a podcast script.
    The actual system behavior is described in the system message below.
    """
    return f"""
Write a conversational podcast script for two hosts, Alice and Bob.

Topic: {topic}

Script requirements:
- The script MUST be formatted as lines starting with the speaker name and a colon, like:
  Alice: ...
  Bob: ...
- Use ONLY the speaker names "Alice" and "Bob".
- Make the tone friendly, informative, and a bit playful.
- Include:
  - A short intro
  - 2–3 main discussion segments
  - A brief closing
- Aim for roughly 800–1200 words.
- Do NOT include narration outside of the dialogue lines.
"""

def generate_script(topic: str) -> str:
    """
    Call the local OpenAI-compatible API (text-generation-webui extension)
    to generate a script for the given topic.
    """
    cfg = CONFIG["llm"]

    base_url = cfg["base_url"].rstrip("/")
    model = cfg["model"]

    user_prompt = build_prompt(topic)

    # OpenAI-style chat completion payload
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant that writes podcast scripts. "
                    "Your output must ONLY be lines of dialogue starting with "
                    "the speaker name and a colon, e.g. 'Alice: ...', 'Bob: ...'. "
                    "No stage directions or narration outside the dialogue lines."
                )
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        "temperature": 0.8,
        "max_tokens": 1024,
    }

    # text-generation-webui OpenAI extension usually exposes /v1/chat/completions
    url = f"{base_url}/v1/chat/completions"

    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    data = resp.json()

    # Standard OpenAI-style response
    try:
        text = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError) as e:
        raise RuntimeError(f"Unexpected LLM response format: {data}") from e

    return text.strip()
