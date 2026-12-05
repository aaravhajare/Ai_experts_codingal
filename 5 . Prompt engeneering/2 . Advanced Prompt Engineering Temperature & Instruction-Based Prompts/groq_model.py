
from openai import OpenAI
from config import Groq_API_KEY

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = MODELS = ["openai/gpt-oss-120b"]

def generate_response(prompt :str , temp : float = 0.3 , max_tokens : int = 512) -> str :

    key = Groq_API_KEY

    if not key :
        return "Error : Api key not found"

    c = OpenAI(api_key=Groq_API_KEY , base_url= GROQ_URL) 

    last_err = None 

    for m in MODELS :

        try :

            r = c.chat.completions.create(
                model = m ,
                messages= [{"role" : "user" , "content" : prompt}],
                max_tokens= max_tokens,
                temperature=temp
            )

            return r.choices[0].message.content

        except Exception as e :

            last_err = e

    return(
        "Groq model failed"
        f"Tried models {MODELS}"
    )