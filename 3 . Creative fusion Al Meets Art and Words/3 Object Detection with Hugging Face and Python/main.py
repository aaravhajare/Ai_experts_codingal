
import os
import io
import time
import random
import requests
import mimetypes
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

MODEL = "facebook/detr-resnet-101"
API = f"https://router.huggingface.co/hf-inference/models/{MODEL}"

# Set the HF_API_KEY environment variable before running this script.
API_KEY = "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"

ALLOWED = {
    ".jpg", ".jpeg", ".png", ".bmp",
    ".gif", ".webp", ".tiff"
}
MAX_MB = 8

EMOJI = {
    "person": "🧍", "car": "🚗", "truck": "🚚",
    "bus": "🚌", "bicycle": "🚲", "motorcycle": "🏍️",
    "dog": "🐶", "cat": "🐱", "bird": "🐦",
    "horse": "🐴", "sheep": "🐑", "cow": "🐮",
    "bear": "🐻", "giraffe": "🦒", "zebra": "🦓",
    "banana": "🍌", "apple": "🍎", "orange": "🍊",
    "pizza": "🍕", "broccoli": "🥦", "book": "📘",
    "laptop": "💻", "tv": "📺", "bottle": "🧴",
    "cup": "🥤"
}


def font(size=18):
    for name in ("DejaVuSans.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass

    return ImageFont.load_default()


def ask_img():
    print("Pick an image from this folder or enter its full path.")

    while True:
        path = input("Image path: ").strip().strip('"').strip("'")

        if not path or not os.path.isfile(path):
            print("File not found.")
            continue

        if os.path.splitext(path)[1].lower() not in ALLOWED:
            print("Unsupported image type.")
            continue

        if os.path.getsize(path) > MAX_MB * 1024 * 1024:
            print("Image size exceeds 8 MB.")
            continue

        try:
            with Image.open(path) as image:
                image.verify()
        except (OSError, ValueError):
            print("Invalid or corrupted image.")
            continue

        return path


def infer(path, img_bytes, tries=8):
    if not API_KEY:
        raise RuntimeError(
            "HF_API_KEY is missing. Set your Hugging Face token "
            "as an environment variable."
        )

    mime, _ = mimetypes.guess_type(path)

    if not mime or not mime.startswith("image/"):
        mime = "application/octet-stream"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": mime
    }

    for attempt in range(tries):
        try:
            response = requests.post(
                API,
                headers=headers,
                data=img_bytes,
                timeout=60
            )
        except requests.RequestException as exc:
            if attempt == tries - 1:
                raise RuntimeError(
                    f"Network request failed: {exc}"
                ) from exc

            time.sleep(min(2 ** attempt, 15))
            continue

        if response.status_code == 200:
            try:
                data = response.json()
            except ValueError as exc:
                raise RuntimeError(
                    "The API returned invalid JSON."
                ) from exc

            if isinstance(data, dict) and "error" in data:
                raise RuntimeError(str(data["error"]))

            if not isinstance(data, list):
                raise RuntimeError(
                    f"Unexpected API response: {str(data)[:300]}"
                )

            return data

        if response.status_code == 503 and attempt < tries - 1:
            print("Model is loading. Retrying...")
            time.sleep(min(2 ** attempt, 15))
            continue

        raise RuntimeError(
            f"API error {response.status_code}: "
            f"{response.text[:300]}"
        )

    raise RuntimeError("Model warm-up timed out.")


def draw(img, detections, threshold=0.5):
    drawer = ImageDraw.Draw(img)
    label_font = font(20)
    counts = {}

    for detection in detections[:50]:
        score = float(detection.get("score", 0))

        if score < threshold:
            continue

        label = detection.get("label", "object")
        box = detection.get("box", {})

        # Standard DETR bounding box format.
        x1 = int(box.get("xmin", 0))
        y1 = int(box.get("ymin", 0))
        x2 = int(box.get("xmax", 0))
        y2 = int(box.get("ymax", 0))

        # Also support x, y, w, h format.
        if x2 <= x1 or y2 <= y1:
            x = int(box.get("x", 0))
            y = int(box.get("y", 0))
            w = int(box.get("w", 0))
            h = int(box.get("h", 0))

            x1, y1, x2, y2 = x, y, x + w, y + h

        # Clamp the box to the image boundaries.
        x1 = max(0, min(x1, img.width - 1))
        y1 = max(0, min(y1, img.height - 1))
        x2 = max(0, min(x2, img.width - 1))
        y2 = max(0, min(y2, img.height - 1))

        if x2 <= x1 or y2 <= y1:
            continue

        color = tuple(random.randint(80, 255) for _ in range(3))

        drawer.rectangle(
            [(x1, y1), (x2, y2)],
            outline=color,
            width=4
        )

        symbol = EMOJI.get(label.lower(), "✨")
        text = f"{symbol} {label} {score * 100:.0f}%"

        text_width = int(drawer.textlength(text, font=label_font))
        text_height = label_font.size + 8

        text_y = max(0, y1 - text_height)

        drawer.rectangle(
            [
                (x1, text_y),
                (min(img.width - 1, x1 + text_width + 8),
                 min(img.height - 1, text_y + text_height))
            ],
            fill=color
        )

        drawer.text(
            (x1 + 4, text_y + 2),
            text,
            font=label_font,
            fill=(0, 0, 0)
        )

        counts[label] = counts.get(label, 0) + 1

    return counts


def main():
    path = ask_img()

    with open(path, "rb") as file:
        image_bytes = file.read()

    try:
        detections = infer(path, image_bytes)
    except RuntimeError as exc:
        print("❌", exc)
        return

    try:
        with Image.open(io.BytesIO(image_bytes)) as source:
            img = source.convert("RGB")
    except OSError as exc:
        print("❌ Could not open image:", exc)
        return

    counts = draw(img, detections, threshold=0.5)

    output = (
        f"annotated_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    )

    img.save(output)
    print(f"✅ Saved: {os.path.abspath(output)}")

    if counts:
        print("\nI found these objects 🥳:")

        for label, count in sorted(
            counts.items(),
            key=lambda item: (-item[1], item[0])
        ):
            symbol = EMOJI.get(label.lower(), "✨")
            print(f" • {symbol} {label}: {count}")

    else:
        print(
            "😵‍💫 No confident detections. "
            "Try a clearer image or lower the threshold."
        )

    print(
        "\n⚠️ Disclaimer: This is an AI model demo. "
        "Detections may be inaccurate or incomplete. "
        "Use it for learning, not safety-critical decisions."
    )


if __name__ == "__main__":
    main()
