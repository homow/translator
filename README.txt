# Persian AI Translator – Offline Multi-Modal Translation Tool

<div align="center">
  <img src="assets/icon.png" width="120" alt="Logo"/>
  <h1>Persian AI Translator</h1>
  <p><strong>Translate Text • Images • Speech → Persian (Farsi)</strong> — 100% Offline & Private</p>

  ![Python](https://img.shields.io/badge/python-3.9%2B-blue)
  ![Windows](https://img.shields.io/badge/platform-windows%2010%2F11-lightgrey)
  ![License](https://img.shields.io/badge/license-MIT-green)
  ![Status](https://img.shields.io/badge/status-ready%20for%20use-success)

</div>

---

### Features

- **Text Translation** (English → Persian) using CTranslate2 + Argos Translate  
- **Image OCR + Translation** (extract text from images and translate)  
- **Speech-to-Text + Translation** (real-time voice input → Persian text)  
- **100% Offline** – No internet required after setup  
- **Privacy First** – All models run locally  
- **Single Executable** – `main.exe` (built with PyInstaller)  
- **Beautiful GUI** powered by **Eel** (HTML/CSS/JS frontend)

---

### Project Structure

```
translate-project/
├── main.py                    → Entry point (GUI + logic)
├── install_model.py           → Downloads required models on first run
├── requirements.txt           → Python dependencies
│
├── translator/
│   ├── __init__.py
│   ├── text_translator.py
│   ├── ocr_translator.py
│   └── speech_translator.py
│
├── models/                    → Pre-downloaded models (git LFS recommended)
│   ├── translate-en_fa-1_5.argosmodel
│   └── vosk/en/...
│
├── tools/
│   ├── ffmpeg/bin/ffmpeg.exe
│   ├── ffmpeg/bin/ffprobe.exe
│   ├── tesseract/tesseract.exe
│   └── tesseract/tessdata/
│
├── assets/                    → UI assets, icons, HTML templates (do not modify)
│
└── setup.bat                  → One-click installer & builder
```

---

### Quick Start (Windows)

1. **Clone or download** this repository
2. Make sure the folder name is exactly: `translate-project`
3. Double-click `setup.bat` → It will:
   - Create virtual environment
   - Install dependencies
   - Download required models (if missing)
   - Build the executable
4. After completion, run:
   ```
   dist/main.exe
   ```

> First run may take 5–15 minutes (model download + build)

---

### Manual Installation (Advanced Users)

```bash
# 1. Create virtual environment
python -m venv .venv
.venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python main.py
```

---

### Included Tools & Models

| Tool                | Purpose                          | Source                          |
|---------------------|----------------------------------|---------------------------------|
| Argos Translate     | English → Persian translation    | LibreTranslate / Argos          |
| CTranslate2         | Fast inference engine            | OpenNMT                         |
| Vosk                | Offline speech recognition       | alphacephei.com/vosk-models     |
| Tesseract OCR       | Image text extraction            | Google Tesseract                |
| FFmpeg              | Audio processing                 | ffmpeg.org                      |

All models are **pre-configured** for optimal performance and size.

---

### Building Executable Manually

```bash
# After setup.bat has run once
pyinstaller --onefile --windowed --icon=assets/icon.ico --add-data "assets;assets" --add-data "models;models" main.py
```

Executable will be in `dist/main.exe`

---

### Screenshots

<div align="center">
  <img src="assets/screenshot1.jpg" width="48%" alt="Text Translation"/>
  <img src="assets/screenshot2.jpg" width="48%" alt="Image OCR + Translate"/>
  <br><br>
  <img src="assets/screenshot3.jpg" width="48%" alt="Voice Input"/>
  <img src="assets/screenshot4.jpg" width="48%" alt="Dark Mode"/>
</div>
