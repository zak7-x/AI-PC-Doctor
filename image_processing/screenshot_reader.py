
import cv2
import pytesseract

from pathlib import Path


# =====================================
# TESSERACT CONFIGURATION
# =====================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# =====================================
# READ TEXT FROM SCREENSHOT
# =====================================

def read_screenshot(image_path):

    image_path = Path(image_path)

    if not image_path.exists():
        return "Screenshot file not found."

    # Load screenshot using OpenCV
    image = cv2.imread(str(image_path))

    if image is None:
        return "Unable to open screenshot."

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Improve text readability
    processed_image = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    # Extract text using Tesseract
    extracted_text = pytesseract.image_to_string(
        processed_image
    )

    return extracted_text.strip()
