# Required External Files (need.md)

These files are **required** for full offline functionality.  
`install_model.py` will attempt to download them automatically on first run.

| File / Model                               | Purpose                              | Direct Download Link                                                                                           | Size     | Notes                                      |
|--------------------------------------------|--------------------------------------|----------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------|
| `translate-en_fa-1_5.argosmodel`           | English → Persian translation model  | https://argos-net.com/v1/translate-en_fa-1_5.argosmodel                                                        | ~250 MB  | Place in `models/`                         |
| `vosk-model-small-en-us-0.15.zip`          | Offline English speech recognition   | https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip                                            | ~45 MB   | Extract to `models/vosk/en/model/`         |
| `tesseract-ocr-w64-setup-5.5.0.exe`        | OCR engine (image → text)            | https://github.com/tesseract-ocr/tesseract/releases/download/5.5.0/tesseract-ocr-w64-setup-5.5.0.20241111.exe | ~25 MB   | Run installer → extract `tesseract.exe` + `tessdata/` to `tools/tesseract/` |

### Instructions (if downloading manually)

1. Download all files above  
2. Place them in the correct folders as shown  
3. Run `setup.bat` or `python install_model.py` to verify and extract

> The app will **not** work fully offline without these files.