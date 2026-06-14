#!/usr/bin/env python3
"""
Simple OCR demo: generates a sample image with text and runs pytesseract OCR.

Usage: python ocr_demo.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "samples"
SAMPLE_PATH = os.path.join(OUT_DIR, "sample_text.png")
OUT_TXT = os.path.join(OUT_DIR, "output.txt")

def generate_sample_text_image(path: str, text: str = "Hello, OCR! 2026"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = Image.new("RGB", (800, 200), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 48)
    except Exception:
        font = ImageFont.load_default()
    w, h = draw.textsize(text, font=font)
    draw.text(((800 - w) / 2, (200 - h) / 2), text, fill=(0, 0, 0), font=font)
    img.save(path)
    print(f"Saved sample image to {path}")

def run_ocr(image_path: str):
    try:
        import pytesseract
    except Exception:
        print("pytesseract is not installed. Install via `pip install -r requirements.txt`.")
        print("Also make sure the Tesseract OCR engine is installed on your system.")
        print("See README.md for instructions.")
        return None

    try:
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
    except Exception as e:
        print("Error running Tesseract:", e)
        return None

def main():
    generate_sample_text_image(SAMPLE_PATH)
    text = run_ocr(SAMPLE_PATH)
    if text is None:
        print("OCR not available. Generated sample image at", SAMPLE_PATH)
        return
    print("Recognized text:")
    print("-----")
    print(text.strip())
    print("-----")
    with open(OUT_TXT, "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved OCR output to", OUT_TXT)

if __name__ == "__main__":
    main()
