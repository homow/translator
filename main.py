import os
import sys

if hasattr(sys, '_MEIPASS'):
    base = sys._MEIPASS
else:
    base = os.path.abspath(os.path.dirname(__file__))

    
ffmpeg_bin = os.path.join(base, "tools", "ffmpeg", "bin")
os.environ["PATH"] += os.pathsep + ffmpeg_bin

import warnings
import logging

if sys.stderr is None:
    sys.stderr = open(os.devnull, 'w')

warnings.filterwarnings("ignore")
logging.getLogger("pydub.converter").setLevel(logging.ERROR)

from pydub import AudioSegment
AudioSegment.converter = os.path.join(ffmpeg_bin, "ffmpeg.exe")
AudioSegment.ffprobe = os.path.join(ffmpeg_bin, "ffprobe.exe")

import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
from translator.text_translator import translate_text
from translator.ocr_translator import extract_text_from_image
from translator.speech_translator import transcribe_and_translate

def translate_input():
    english = input_box.get("1.0", tk.END).strip()
    if not english:
        messagebox.showwarning("Warning", "Please enter some text.")
        return
    try:
        translation = translate_text(english)
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translation)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def translate_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if not file_path:
        return
    try:
        result = extract_text_from_image(file_path)
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def translate_audio():
    path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if not path:
        return
    try:
        ext = os.path.splitext(path)[-1].lower()
        if ext == ".wav":
            result = transcribe_and_translate(path)
        elif ext == ".mp3":
            temp = "temp.wav"
            audio = AudioSegment.from_mp3(path)
            audio = audio.set_channels(1).set_frame_rate(16000).set_sample_width(2)
            audio.export(temp, format="wav")
            if not os.path.exists(temp):
                raise FileNotFoundError("Conversion failed: temp.wav was not created.")
            result = transcribe_and_translate(temp)
            os.remove(temp)
        else:
            result = "Unsupported file type."
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)
    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Offline Translator")
root.geometry("700x500")

tk.Label(root, text="English Text:", font=("Segoe UI", 11)).pack(anchor='w', padx=10, pady=(10, 0))
input_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Segoe UI", 11), height=8)
input_box.pack(expand=False, fill='x', padx=10)

tk.Button(root, text="Translate", font=("Segoe UI", 11), command=translate_input).pack(pady=5)
tk.Button(root, text="Select Image (png/jpg)", font=("Segoe UI", 11), command=translate_image).pack(pady=5)
tk.Button(root, text="Select Audio (wav/mp3)", font=("Segoe UI", 11), command=translate_audio).pack(pady=5)

tk.Label(root, text="Persian Translation:", font=("Segoe UI", 11)).pack(anchor='w', padx=10)
output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Segoe UI", 11))
output_box.pack(expand=True, fill='both', padx=10, pady=(0, 10))

root.mainloop()
