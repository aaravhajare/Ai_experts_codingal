
import base64
import os
import mimetypes
import requests

API_URL = "https://router.huggingface.co/v1/chat/completions"

# Set HF_TOKEN in your Windows environment before running.
API_KEY = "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"

MODELS = [
    "zai-org/GLM-4.5V",
    "Qwen/Qwen2.5-VL-72B-Instruct",
    "Qwen/Qwen2.5-VL-32B-Instruct",
    "google/gemma-3-27b-it",
]


def data_url(image_bytes: bytes, filename: str) -> str:
    """Convert image bytes to a base64 data URL."""
    mime_type, _ = mimetypes.guess_type(filename)
    mime_type = mime_type or "image/jpeg"

    encoded = base64.b64encode(image_bytes).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def extract_err(response: requests.Response) -> str:
    """Extract a useful API error message."""
    try:
        data = response.json()
        error = data.get("error", "Unknown API error")

        if isinstance(error, dict):
            return error.get("message", str(error))

        return str(error)

    except (ValueError, AttributeError):
        return (
            response.text.strip()
            or response.reason
            or "Request failed."
        )


def box(title: str, lines: list[str], icon: str = "") -> None:
    """Print a simple terminal box."""
    content = [f"{icon} {title}".strip(), *lines]
    width = max(30, *(len(line) for line in content))

    print("\n+" + "-" * (width + 2) + "+")
    for line in content:
        print(f"| {line.ljust(width)} |")
    print("+" + "-" * (width + 2) + "+")


def caption_image() -> None:
    if not API_KEY:
        box(
            "Configuration error",
            [
                "HF_TOKEN is not configured.",
                "Set your Hugging Face access token",
                "in the Windows environment first.",
            ],
            "!",
        )
        return

    img_src = (
        input("Enter filename (default: test.jpg): ").strip()
        or "test.jpg"
    )

    try:
        with open(img_src, "rb") as file:
            image_bytes = file.read()

        if not image_bytes:
            raise ValueError("The image file is empty.")

    except (OSError, ValueError) as error:
        box(
            "File error",
            [
                f"File: {img_src}",
                f"Reason: {error}",
            ],
            "!",
        )
        return

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    image = data_url(image_bytes, img_src)

    base_payload = {
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "Give a short, accurate caption "
                            "for this image in one sentence."
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": image},
                    },
                ],
            }
        ],
        "max_tokens": 60,
        "temperature": 0.2,
        "stream": False,
    }

    errors = []

    for model in MODELS:
        print(f"\nTrying model: {model}")

        payload = {**base_payload, "model": model}

        try:
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=120,
            )

            if not response.ok:
                error = extract_err(response)
                errors.append(f"{model}: {error}")
                print(f"Model failed: {error}")
                continue

            data = response.json()

            choices = data.get("choices", [])
            if not choices:
                errors.append(f"{model}: No choices returned.")
                continue

            message = choices[0].get("message", {})
            caption = message.get("content", "")

            if isinstance(caption, list):
                caption = " ".join(
                    part.get("text", "")
                    for part in caption
                    if isinstance(part, dict)
                )

            caption = str(caption).strip()

            if caption:
                box(
                    "Image caption generated",
                    [
                        f"Image: {img_src}",
                        f"Model: {model}",
                        f"Caption: {caption}",
                    ],
                    "✓",
                )
                return

            errors.append(f"{model}: Empty caption.")

        except requests.RequestException as error:
            errors.append(f"{model}: Request failed: {error}")

        except ValueError as error:
            errors.append(f"{model}: Invalid JSON response: {error}")

    box(
        "Caption generation failed",
        [
            f"Image: {img_src}",
            *errors,
        ],
        "!",
    )


def main() -> None:
    caption_image()


if __name__ == "__main__":
    main()
