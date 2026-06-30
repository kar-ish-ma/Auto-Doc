import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

pdf_path = "input.pdf"
text_output = "output.txt"

text = ""

with fitz.open(pdf_path) as doc:
    for page in doc:
        # Try grabbing text directly (no OCR)
        page_text = page.get_text()
        if page_text.strip():
            text += page_text + "\n"
        else:
            # Fallback to OCR if it's an image
            pix = page.get_pixmap()
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            text += pytesseract.image_to_string(img) + "\n"

with open(text_output, "w", encoding="utf-8") as f:
    f.write(text)

print("✅ Text extracted and saved to", text_output)
