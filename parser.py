import pdfplumber
import io
import sys
import os
import tempfile
from pathlib import Path
from PIL import Image

# ── RxLens ML Model Integration ──────────────────────────────────────────────
sys.path.append(str(Path(__file__).parent.parent))

rxlens_ocr = None
rxlens_normalizer = None

def load_rxlens():
    global rxlens_ocr, rxlens_normalizer
    if rxlens_ocr is None:
        try:
            from rxlens_model__2___1_ import OCRPipeline, ImageNormalizer
            rxlens_ocr = OCRPipeline()
            rxlens_normalizer = ImageNormalizer
            print("✅ RxLens ML Model Loaded!")
        except Exception as e:
            print(f"⚠ RxLens not available: {e} — using Tesseract fallback")
            rxlens_ocr = None
    return rxlens_ocr

# Try loading on startup
load_rxlens()

# ── Main extract function ─────────────────────────────────────────────────────
def extract_text(file_bytes: bytes, filename: str) -> str:
    try:
        if filename.endswith(".pdf"):
            return extract_from_pdf(file_bytes)
        elif filename.endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp")):
            return extract_from_image(file_bytes)
        elif filename.endswith(".txt"):
            return file_bytes.decode("utf-8", errors="ignore")
        else:
            try:
                return extract_from_pdf(file_bytes)
            except:
                return extract_from_image(file_bytes)
    except Exception as e:
        print(f"PARSER ERROR: {e}")
        raise e

def extract_from_pdf(file_bytes: bytes) -> str:
    # Try text layer first (fastest)
    text_parts = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    result = "\n".join(text_parts)

    # If no text layer — use RxLens OCR on PDF pages
    if not result.strip():
        print("PDF has no text layer — using RxLens OCR...")
        result = extract_pdf_with_rxlens(file_bytes)

    return result

def extract_pdf_with_rxlens(file_bytes: bytes) -> str:
    try:
        import fitz
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        all_text = []
        for page in doc:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img_bytes = pix.tobytes("png")
            text = extract_from_image(img_bytes)
            all_text.append(text)
        return "\n".join(all_text)
    except Exception as e:
        print(f"PDF OCR error: {e}")
        return ""

def extract_from_image(file_bytes: bytes) -> str:
    ocr = load_rxlens()

    if ocr is not None:
        # ── RxLens ML Pipeline ──────────────────────────────────────────
        try:
            print("RxLens: Processing image with ML pipeline...")
            image = Image.open(io.BytesIO(file_bytes))
            if image.mode != "RGB":
                image = image.convert("RGB")

            # Step 1: RxLens ImageNormalizer — binarize, upscale, denoise
            normalized = rxlens_normalizer.normalize(image)
            print("RxLens: Image normalized ✅")

            # Step 2: Save temp file for OCR
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
                normalized.save(tmp.name)
                tmp_path = tmp.name

            # Step 3: RxLens multi-pass OCR
            text = ocr.extract(tmp_path)
            os.unlink(tmp_path)

            print(f"RxLens: Extracted {len(text)} characters ✅")
            return text.strip()

        except Exception as e:
            print(f"RxLens error: {e} — falling back to Tesseract")

    # ── Tesseract Fallback ──────────────────────────────────────────────
    print("Using Tesseract OCR fallback...")
    try:
        import pytesseract
        pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        image = Image.open(io.BytesIO(file_bytes))
        if image.mode != "RGB":
            image = image.convert("RGB")
        text = pytesseract.image_to_string(image, lang="eng")
        return text.strip()
    except Exception as e:
        print(f"Tesseract error: {e}")
        return ""