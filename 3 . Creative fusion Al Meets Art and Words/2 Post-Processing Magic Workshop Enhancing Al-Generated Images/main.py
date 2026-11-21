import os
import time

from huggingface_hub import InferenceClient
from PIL import Image, ImageEnhance, ImageFilter


# Get your Hugging Face token from an environment variable.
HF_TOKEN = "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"

if not HF_TOKEN:
    raise ValueError(
        "HF_TOKEN environment variable is not set."
    )


# Create Hugging Face client
client = InferenceClient(
    api_key=HF_TOKEN,
    provider="auto"
)


def generate_img_from_txt(prompt):
    """Generate an image from a text prompt."""

    last_error = None

    for attempt in range(3):

        try:
            print(f"Generating image... Attempt {attempt + 1}/3")

            image = client.text_to_image(
                prompt=prompt,
                model="black-forest-labs/FLUX.1-schnell"
            )

            return image.convert("RGB")

        except Exception as e:

            last_error = e

            print(f"Generation failed: {e}")

            if attempt < 2:
                print("Retrying in 5 seconds...")
                time.sleep(5)

    raise RuntimeError(
        f"Image generation failed after 3 attempts: {last_error}"
    )


def process_img(image):
    """Apply post-processing effects to the image."""

    image = ImageEnhance.Brightness(image).enhance(1.2)

    image = ImageEnhance.Contrast(image).enhance(1.3)

    image = image.filter(
        ImageFilter.GaussianBlur(radius=2)
    )

    return image


def main():

    print("Welcome to the Post-Processing Magic Workshop!")
    print(
        "This program generates an image from text "
        "and applies post-processing effects."
    )
    print("Type 'exit' to quit.\n")

    while True:

        inp = input(
            "Enter the description of the image you want to generate: "
        ).strip()

        if inp.lower() == "exit":
            print("Goodbye!")
            break

        if not inp:
            print("Please enter a prompt.")
            continue

        try:

            print("\nGenerating image...")

            image = generate_img_from_txt(inp)

            print("Applying post-processing effects...")

            processed_image = process_img(image)

            processed_image.show()

            save_option = input(
                "Do you want to save the image? (yes/no): "
            ).strip()

            if save_option.lower() == "yes":

                filename = input(
                    "Enter file name: "
                ).strip()

                if not filename:
                    filename = "generated_image"

                processed_image.save(
                    f"{filename}.png"
                )

                print(
                    f"Image saved successfully as "
                    f"{filename}.png"
                )

            print("-" * 80)
            print()

        except Exception as e:

            print(f"An error occurred: {e}")
            print()


if __name__ == "__main__":
    main()