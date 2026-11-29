
from groq2 import generate_response


def prompt_engineering():

    print("Welcome to Prompt Engineering Activity!")

    vague = input("Enter a vague prompt: ")

    print(f"\nResponse to vague prompt: {vague}")
    print(generate_response(vague))

    specific = input("\nNow make your prompt more specific: ")

    print("\nResponse to specific prompt:")
    print(generate_response(specific))

    context = input("\nNow add context to your specific prompt: ")

    final_prompt = f"{specific}\nAdditional context: {context}"

    print("\nResponse to context-enriched prompt:")
    print(generate_response(final_prompt))


if __name__ == "__main__":
    prompt_engineering()
