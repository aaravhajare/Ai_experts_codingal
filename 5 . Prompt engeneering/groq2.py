import config

from config import Groq_API_KEY

from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = getattr(config, "GROQ_MODELS", ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b", "allam-2-7b"])


def generate_response(prompt : str , temprature : float = 0.3 , max_tokens : int = 512) :

    key = Groq_API_KEY

    if not key :

        return("Error : Api key missing")

    c = OpenAI(api_key= key , base_url= GROQ_URL)

    last_err = None

    for m in MODELS :

        try :

            r = c.chat.completions.create(
                model= m,
                messages=[
                    {
                        "role" : "user" , 
                        "content" : prompt
                    }
                ],
                temperature= temprature,
                max_tokens= max_tokens,
            )
            return r.choices[0].message.content

        except Exception as e :
            last_err = e

    return(
        "Groq model failed"
        f"Tried model {MODELS}"
    )