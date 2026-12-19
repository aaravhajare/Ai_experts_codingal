
from config import open_router_Api_key
from openai import OpenAI

open_router_url = "https://openrouter.ai/api/v1"

MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
    "qwen/qwen3.8-27b"
]


def _generate_resposne(prompt : str , temp : float = 0.3 , max_tokens : int = 1024) -> str :

    llm = OpenAI(api_key=open_router_Api_key , base_url=open_router_url)

    last_err = None 

    for model in MODELS :

        try : 
            extra = {"reasoning_effort" : "low"} if "gpt-oss" in model else ""

            response = llm.chat.completions.create(
                model = model ,
                messages= [{
                    "role" : "user",
                    "content" : prompt
                }],

                temperature= temp,
                max_tokens=max_tokens,
                **extra,
            )
            text = response.choices[0].message.content

            if text and text.strip() :
                return text

            last_err = Exception(f"{model} gave an empty answer")

        except Exception as e :
            last_err = e

    return (
        "open router model failed",
        f"tried models : {model}"
    )


