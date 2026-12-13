
from config import open_router_Api_key
from openai import OpenAI

open_router_url = "https://openrouter.ai/api/v1"

MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
    "qwen/qwen3.8-27b"
]

def generate_response(prompt : str , temp : float = 0.3 , max_tokens : int = 512) -> str :

    c = OpenAI(api_key=open_router_Api_key , base_url= open_router_url)

    last_err = None

    for model in MODELS :

        try : 

            extra = {"reasoning_effort" : "low"} if "gpt-oss" in model else {}

            r = c.chat.completions.create(
                model = model ,
                messages = [{
                    "role" : "user",
                    "content" : prompt
                }],
                temperature= temp,
                max_tokens=max_tokens,
                **extra,
            )
            text = r.choices[0].message.content

            if text and text.strip() :
                return text

            last_err = Exception(f"{model} gave an empty answer")

        except Exception as e :
            last_err = e

    return(
        "Open router model failed"
        f"Tried models : {MODELS}"
    )