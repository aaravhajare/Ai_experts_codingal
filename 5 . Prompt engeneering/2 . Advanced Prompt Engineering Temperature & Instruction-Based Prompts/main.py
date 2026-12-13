
from groq_model import generate_response
import time


def temp_prompt_activity() :
ss
    print("=" * 70)
    print("Advanced prompt engeenering : temprature + instructions")
    print("=" * 70)

    print("1 , Temprature exploration")
    base = input("Enter a creative prompt : ").strip()

    for t , label in [ (0.1, "LOW (0.1) - Deterministic"),(0.5, "MEDIUM (0.5) - Balanced"),(0.9, "HIGH (0.9) - Creative")]:
        print(f"---- {label} ----")
        print(generate_response(base , temp=t , max_tokens=512))
        time.sleep(1)


    print("2 . Instruction-based prmpts") 
    topic = input("Choose a topic climate , space exploration").strip() 

    prompts = [
        f"Summarize key facts about {topic} in 3-4sentences.",
        f"Explain {topic} as if I'm a 10-year-old child.",
        f"Write a pro/con list about {topic}.",
        f"create a fictional news headline from 2050 about{topic}.",
    ]   

    for i , p in enumerate(prompts , 1) :
        print("----- Instructions -----")
        print(generate_response(p , temp=0.7 , max_tokens=512))
        time.sleep(1)


    print("3 . Your Own Instruction prompt")
    custom = input("Enter your own instruction-based prompt : ").strip()

    try :

        temp = float(input("set temprature (0.1 - 1.0) : ")).strip()

        if not (0.1 <= temp <= 1.0) : raise ValueError

    except ValueError :
        print("Invalid temprature")
        temp = 0.7

    print(f"------- Your prompt @ Temprature {temp} -------")
    print(generate_response(custom , temp=temp , max_tokens=512))


def pseudo_stream(text , delay = 0.013) :

    for ch in text :

        print(ch , end="" , flush=True)
        time.sleep(delay)

    print()

def bonus_stream() :

    choice = input("Bonus : streaming linke output? (y/n) : ").lower().strip()

    if choice == "y" :
        p = input("Enter a prompt : ").strip()
        out = generate_response(p , temp=0.7 , max_tokens=512)
        print("Streaming like response (not real streaming")
        pseudo_stream(out) 

if __name__ == "__main__" :
    temp_prompt_activity()
    bonus_stream()
    
