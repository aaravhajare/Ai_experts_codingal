
from openai import OpenAI
from config import Groq_API_KEY

GROQ_URL = "https://openrouter.ai/api/v1"

MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
    "qwen/qwen3.8-27b"
]


def generate_response(
    prompt: str,
    temperature: float = 0.3,
    max_tokens: int = 512
) -> str:

    if not Groq_API_KEY:
        return "Error: API key not found."

    client = OpenAI(
        api_key=Groq_API_KEY,
        base_url=GROQ_URL
    )

    last_err = None

    for model in MODELS:

        try:
            extra = (
                {"reasoning_effort": "low"}
                if "gpt-oss" in model
                else {}
            )

            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                **extra
            )

            result = response.choices[0].message.content

            if result and result.strip():
                return result.strip()

            last_err = Exception(
                f"{model} returned an empty response."
            )

        except Exception as e:
            last_err = e
            print(f"[ERROR] {model}: {e}")

    return (
        "Groq model failed.\n"
        f"Models tried: {MODELS}\n"
        f"Last error: {last_err}"
    )
