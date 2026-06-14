# OCR Demo — Image/Text Recognition

This small project demonstrates text recognition (OCR) using a pre-trained engine (Tesseract) via the `pytesseract` Python wrapper.

Files added
- [ocr_demo.py](ocr_demo.py) — Generates a sample image and runs OCR.
- [requirements.txt](requirements.txt) — Python dependencies.

Quick setup (Windows)

1. Install Python 3.8+ from https://www.python.org/
2. Install Tesseract OCR engine:
   - Download the Windows installer from https://github.com/UB-Mannheim/tesseract/wiki
   - Run the installer and note the installation path (e.g. `C:\Program Files\Tesseract-OCR`).
3. Install Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. (Optional on Windows) If Tesseract is not on your PATH, set `pytesseract.pytesseract.tesseract_cmd` in code or add the installation folder to your PATH.

Run the demo

```powershell
python ocr_demo.py
```

What to expect
- The script generates `samples/sample_text.png` containing sample text.
- If `pytesseract` and the Tesseract engine are available, the script prints recognized text and writes `samples/output.txt`.
- If Tesseract is not available, the script still creates the sample image for you to inspect.

Notes
- This demo uses the external Tesseract engine (pre-trained) for OCR. Installing the engine is required to perform real OCR.
- The approach is minimal so you can extend it to other images or replace the backend with cloud OCR services if desired.
