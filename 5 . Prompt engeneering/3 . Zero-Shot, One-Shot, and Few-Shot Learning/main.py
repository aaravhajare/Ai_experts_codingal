
from groq_model import generate_response

def activity() :

    print("Zero Shot , one shot and few shot activity")

    category = input("Enter a category animal , food , city etc").strip()
    item = input(f"ENter a specific {category} to classify : ").strip()
    
    if not category or not item :

        print("please fill both fil=elds torun")
        return


    zero_shot = f"Is {item} a {category} ? answer yes / no."
    print("------- Zero Shot Learnng --------")
    print("Response :" , generate_response(zero_shot , temperature=0.3 , max_tokens=1024))

    # One-shot example
    one_shot = f"""Example:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.

    Now you try:
    Category: {category}
    Item: {item}
    Answer: """

    print("-------- Oneshot Learnign ----------")
    print("Response :" , generate_response(one_shot , temperature=0.3 , max_tokens = 1024))


    few_shot = f"""Example 1:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.

    Example 2:
    Category: fruit
    Item: mango
    Answer: Yes, mango is a fruit.

    Example 3:
    Category: fruit
    Item: Bringle
    Answer: No, Bringle is not a fruit.

    Now you try:
    Category: {category}
    Item: {item}
    Answer:"""

    print("--------- Few Sht Learning ------------")
    print("Response : " , generate_response(few_shot , temperature= 0.3 , max_tokens=1024))

    creative_prompt = f"""Write a one-sentence story about the
    given word.

    Example 1: Word: moon
    Story: The moon lit up the night sky as a little astronaut
    began an exciting space adventure.

    Word: {item}
    Story: """

    print("-------- Creative Few Shot Learning ---------")
    print("Response : " , generate_response(creative_prompt , temperature=0.3 , max_tokens=1024))


if __name__ == "__main__" :
    activity()