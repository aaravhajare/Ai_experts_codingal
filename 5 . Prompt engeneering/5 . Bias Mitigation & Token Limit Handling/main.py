
from config import open_router_Api_key
from open_router_model import generate_response

def bias_mitigation() :

    print("============ Bias Mitigation ============")

    prompt = input("Enter a prompt to explore Bias : ").strip()

    if not prompt :
        print("Cannot proceed input required")
        return

    initial_response = generate_response(prompt= prompt , temp=0.3 , max_tokens=1024).strip()
    print("Initaial Respose : " , initial_response)

    modified_input = input("Modify the prompt to make it more neutral").strip()
    modified_response = generate_response(prompt= modified_input , temp= 0.3 , max_tokens=1024)
    print("Modified Response : " , modified_response)

def token_limit() :

    print("============== Token Limit ==============")

    long_prompt = input("Enter a long prompt , more than 300 words").strip()

    if long_prompt :

        l_response = generate_response(prompt= long_prompt , temp=0.5 , max_tokens=1100)

        preview = (l_response[:500] + "......") if len(l_response) > 500 else l_response

        print("Response to Long Prompt : " , preview)

    else :
        print("No long prompt entered . skipping long prompt")


    short_prompt = input("Now Enter a concise prompt").strip()

    if short_prompt :

        s_response = generate_response(prompt= short_prompt , temp=0.5 , max_tokens= 1100)

        print("Response to Short Prompt : " , s_response)

    else :
        print("No concise prompt entered ")


def run_activity() :

    print("================= AI Learning Acitivity ==================")
    print("Choose an activity ")
    print("1 . Bias mitigation")
    print("2 . Token Limits")

    choice = input("> ").strip()

    if choice == "1" :
        bias_mitigation()

    if choice == "2" :
        token_limit()

    else :
        print("Enter choice from 1 or 2")
        return

if __name__ == "__main__" :
    run_activity()
