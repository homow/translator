# How to Install & Run

### One-Click Setup (Recommended for Windows)

1. Download or clone this repository  
2. Make sure the main folder is named exactly: `translate-project`  
3. Double-click the file **`setup.bat`**  
4. Wait patiently (first run takes 5–15 minutes) — it will automatically:
   - Create a virtual environment (`.venv`)
   - Install all dependencies from `requirements.txt`
   - Download required translation & speech models (if missing)
   - Build the standalone executable using PyInstaller

5. When finished, go to the `dist` folder and run:  
   **`dist/main.exe`**

Done! The app is ready to use — 100% offline

---

### Manual Installation (Advanced Users)

```bash
# 1. Open terminal in project folder
python -m venv .venv
.venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python main.py
```

---

### Important Notes

- Do **NOT** rename or move the following folders — the app depends on their exact paths:
  - `translator/`
  - `models/`
  - `tools/ffmpeg/`
  - `tools/tesseract/`
  - `assets/`
- The `assets` folder contains UI files and images — **do not modify or delete** them
- First launch may be slow due to model download and initialization
- All models and tools are bundled for **full offline operation**

---

### Project Successfully Built When You See These Folders

```
translate-project/
├── .venv/          (virtual environment)
├── build/          (PyInstaller temp files)
├── dist/           ← Contains the final main.exe
└── main.spec       (PyInstaller config)
```

Now just run `dist/main.exe` and enjoy your private Persian AI translator!
