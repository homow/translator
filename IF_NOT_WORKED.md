### Building the Executable (For Developers)

The project includes a ready-to-use `setup.bat` that handles everything automatically.  
If you want to rebuild the executable manually, use this optimized PyInstaller command:

```bash
pyinstaller \
  --noconfirm \
  --onedir \
  --windowed \
  --icon=assets/icon.ico \
  --name="Persian AI Translator" \
  --hidden-import=vosk \
  --collect-submodules=vosk \
  --collect-all=ctranslate2 \
  --collect-all=argostranslate \
  --collect-all=pytesseract \
  --add-data "models/translate-en_fa-1_5.argosmodel;models" \
  --add-data "models/vosk/en/model;models/vosk/en/model" \
  --add-data "tools/ffmpeg/bin;tools/ffmpeg/bin" \
  --add-data "tools/tesseract;tools/tesseract" \
  --add-data "assets;assets" \
  --exclude-module=tkinter \
  --exclude-module=matplotlib \
  main.py
```

#### Key Flags Explained

| Flag                                 | Purpose                                                      |
|--------------------------------------|---------------------------------------------------------------|
| `--onedir`                           | Creates a folder with all dependencies (easier debugging)    |
| `--windowed`                         | No console window on Windows                                 |
| `--hidden-import=vosk`               | Forces inclusion of Vosk (dynamic import)                    |
| `--collect-submodules=vosk`          | Includes all internal Vosk modules                           |
| `--collect-all`                      | Ensures large C++ backends are fully bundled                 |
| `--add-data "path;dest"`             | Copies models and tools into the final build                 |
| `--icon=assets/icon.ico`             | Sets custom app icon                                         |

After build:
- Executable will be in: `dist/main/` (folder mode)
- Or use `--onefile` instead of `--onedir` for a single `.exe` (slower startup)

> Tip: The included `setup.bat` runs a slightly optimized version of this command automatically.