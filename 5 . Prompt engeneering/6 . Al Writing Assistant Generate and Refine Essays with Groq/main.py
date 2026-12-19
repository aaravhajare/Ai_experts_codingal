
from model import _generate_resposne

def _details_essay() :

    print("========AI Writing Assistant==========")

    p = input("Enter the topic or description of the essay : ")

    t = input("What tpr of essay you want : ")

    lengths = ["300 words", "900 words", "1200 words", "2000words"]
    print("Select essay word count:")

    for i , l in enumerate(lengths , 1) : print(f"{i} ) {l} ) ")

    try :

        idx = int(input("> ").strip())
        length = lengths[idx - 1] if 1 <= idx <= len(lengths) else "300 words"

    except ValueError :
        length = "300 words"

    target_audience = input("Target audience : ").strip()



def _generate_essay(details) :

    try :

        temp = float(input("Enter temprature : ").strip())

        if not (0.0 <= temp <= 1.0) : raise ValueError

    except ValueError :
        print("Invaild temprature using 0.3")
        temp = 0.3

    
    essay_p = f"""
    Write a {details["essay_type"]} essay on "{details["topic"]}".

    Length: {details["length"]}

    Writing guidelines:
    1. Begin with a captivating introduction that grabs attention.
    2. Organize the main content into meaningful, well-connected paragraphs.
    3. Explain important ideas with relevant examples, facts, and insights.
    4. Use a professional, natural, and engaging writing style.
    5. Make the content informative, descriptive, and interesting to read.
    6. Use smooth transitions between paragraphs.
    7. Avoid repetition, unnecessary explanations, and overly complex words.
    8. Maintain a balance between description, explanation, and storytelling.
    9. End with a memorable conclusion that reinforces the central message.

    Keep the essay concise, polished, and engaging.
    Every paragraph should provide meaningful value.
    Avoid making it unnecessarily lengthy or boring.
    """


    intro = _generate_resposne(essay_p , temp = temp , max_tokens= 1024)

    print("+++++++++++++ Generated Response +++++++++++++")
    print(intro)

def _main() :
    print("Welcome to the AI Writing Assistat ")
    print("AI : What you you like me to write about : ")
    details = _details_essay()
    _generate_essay(details)

if __name__ == "__main__" :
    _main()