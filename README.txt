برای نصب این پروژه
ابتدا
فایل file.txt رو بخون
سپس فایل need.txt رو دانلود کن

و کل ساختار اصلی پروژه به این شکل باید باشه در نهایت:


translate-project/
├── main.py
├── install_model.py
├── requirements.txt
|
├── translator/
│   ├── init.py
│   ├── text_translator.py
│   ├── ocr_translator.py
│   └── speech_translator.py
|
├── models/
│   ├── translate-en_fa-1_5.argosmodel
│   └── vosk/
│       └── en/
 |         |_ __model\ am - conf ....
│          
└── tools/
|  └── ffmpeg/
|       └── bin/
|           ├── ffmpeg.exe
|          └── ffprobe.exe
|
|
|
|
|___tesseract\
|     |____________tessdata\
|      |_____________tesseract.exe
|
|
|
|
|___vosk\


یه سری فایل اضافه هم گذاشتم توی پوشه اصلی ک شامل assets و اینا هست
اینارو همینطوری گذاشتم و برای راهنمایی بیشتره
دست نزنید بهش


سپس وقتی مطمئن شدید ساختار پروژه دقیقا به همین شکله و اسم پوشه ها دقیقا مثل همینه(اگر نیست تغییرشون بدید)
فایل setup.bat رو اجرا و منتظر بمونید
تا پوشه های 
.venv
build
dist
ساخته بشن
و فایل main.exe ک در پوشه dist قرار داره رو اجرا کنید و تمام