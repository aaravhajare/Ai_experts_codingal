
from open_router_model import generate_response

def rl() :

    print("================ RL Activity ================")

    prompt = input("Enter  a prompt for ai model").strip()

    if not prompt :
        print("Please enter a prompt to start the activity")
        return

    initial_response = generate_response(prompt , temp=0.3 , max_tokens=1024)
    print("Initail Ai response" , initial_response)

    try :

        rating = int(input("Enter rating (1-5)").strip())

        if rating < 1 or rating > 5 :
            print("Invalid rating")
            rating = 3

    except ValueError:
        print("INvalid raitng")
        rating = 3

    feed_back = input("PLease enter feedback for improvement : ").strip()

    improved_response = f"Initial Response : {initial_response} \n Feed back : {feed_back} \n Improved Response : {improved_response}"


def role_based_prompt() :

    print("============ Role BAse Prompt ============")

    category = input("Enter a category").strip()

    item = input(f"Enter a specific item / topic of {category}").strip()

    if not category :

        print("PLease Enter both fields to run activity")
        return

    teacher_p = f"You are an teacher . Explain {item} of {category} in simple easy understanding terms."

    expert_p = f"You are a n Expert  in {category} . Explain the {item} in a deatil , practical , technical manner."

    print(f"================ Teacher Response ===================== \n {generate_response(prompt= teacher_p , temp=0.3 , max_tokens= 1024)}")
    print(f"================ Expert Response ===================== \n {generate_response(prompt= expert_p , temp=0.3 , max_tokens= 1024)}")

