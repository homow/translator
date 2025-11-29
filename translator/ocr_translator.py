from PIL import Image
import pytesseract
import sys
import os
from translator.text_translator import translate_text

if hasattr(sys, '_MEIPASS'):
    tess_path = os.path.join(sys._MEIPASS, "tesseract", "tesseract.exe")
    tessdata_path = os.path.join(sys._MEIPASS, "tesseract", "tessdata")
else:
    tess_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tesseract", "tesseract.exe"))
    tessdata_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tesseract", "tessdata"))

pytesseract.pytesseract.tesseract_cmd = tess_path
os.environ["TESSDATA_PREFIX"] = tessdata_path

def extract_text_from_image(image_path):
    image = Image.open(image_path)
    english = pytesseract.image_to_string(image, lang="eng").strip()
    if not english:
        return "No text found in image."
    return translate_text(english)
