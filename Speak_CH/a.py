import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║   ____                   _       ____ _     _                        ║
║  / ___| _ __   ___  __ _| | __  / ___| |__ (_)_ __   ___  ___  ___   ║
║  \___ \| '_ \ / _ \/ _` | |/ / | |   | '_ \| | '_ \ / _ \/ __|/ _ \  ║
║   ___) | |_) |  __/ (_| |   <  | |___| | | | | | | |  __/\__ \  __/  ║
║  |____/| .__/ \___|\__,_|_|\_\  \____|_| |_|_|_| |_|\___||___/\___|  ║
║        |_|                                                           ║
║                                                                      ║
║               🏮  MADE FOR LEARNING MANDARIN (普通话)  🏮            ║
╚══════════════════════════════════════════════════════════════════════╝
""")

print("""
┌─────────────────────────────────────────┐
│             PILIH LEVEL                 │
├─────────────────────────────────────────┤
│  [1] Easy   🟢  (Kosakata Dasar)        │
│  [2] Medium 🟡  (Kata Benda & Kerja)    │
│  [3] Hard   🔴  (Frasa & Kalimat)       │
│  [4] Asian  🇨🇳  (Mode Tantangan Penuh)  │
└─────────────────────────────────────────┘
""")

level = int(input("👉 Masukkan pilihan (1-4): "))

point = 0

# SOAL
if level == 1:
    words = [
        'apel', 
        'pesawat',
        'roti',
        'taksi',
        'istri'
    ]

elif level == 2:
    words = [
        'perusahaan',
        'mengendarai mobil',
        'roket',
        'kereta api',
        'singa'
    ]

elif level == 3:
    words = [
        'mie ayam',
        'empat puluh empat',
        'daging kambing sangat enak',
        'Aku dan kamu adalah orang Tionghoa',
        'Saya sangat mencintaimu'
    ]

elif level == 4:
    words = [
        'orang tionghoa berbicara bahasa mandarin',
        'empat puluh empat singa memakan empat puluh empat batu',
        'kucingku di bawah meja sedang memakan tikus',
        'Saya adalah manusia Tionghoa dan manusia Amerika',
        'Menurut saya, Orang Amerika adalah orang Indonesia'
    ]

else:
    print("Level tidak valid!")

# KUNCI JAWABAN MANDARIN
answers = {
    1: {
        'apel': '苹果',
        'pesawat': '飞机',
        'roti': '面包',
        'taksi': '出租车',
        'istri': '妻子'
    },

    2: {
        'perusahaan': '公司',
        'mengendarai mobil': '开车',
        'roket': '火箭',
        'kereta api': '火车',
        'singa': '狮子'
    },

    3: {
        'mie ayam': '鸡肉面',
        'empat puluh empat': '四十四',
        'daging kambing sangat enak': '羊肉很好吃',
        'Aku dan kamu adalah orang Tionghoa': '我和你都是中国人',
        'Saya sangat mencintaimu': '我非常爱你'
    },

    4: {
        'orang tionghoa berbicara bahasa mandarin': '中国人说普通话',
        'empat puluh empat singa memakan empat puluh empat batu': '四十四只狮子吃四十四块石头',
        'kucingku di bawah meja sedang memakan tikus': '我的猫正在桌子下面吃老鼠',
        'Saya adalah manusia Tionghoa dan manusia Amerika': '我是中国人，也是美国人',
        'Menurut saya, Orang Amerika adalah orang Indonesia': '在我看来，美国人是印度尼西亚人'
    }
}

# ACAK SOAL
random.shuffle(words)

translator = Translator()

print("\n=== CHINESE CHALLENGE START ===")

for i in range(5):

    kata = random.choice(words)

    duration = 10
    sample_rate = 44100

    print(f"\n===== ROUND {i + 1}/5 =====")
    print("Translate this to Mandarin:")
    print("Question:", kata)
    print("Answer now...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wav.write("output.wav", sample_rate, recording)

    print("Recording finished. Recognizing speech...")

    recognizer = sr.Recognizer()

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(
            audio,
            language="zh-CN"
        )

        print("Kamu mengatakan:", text)

        correct_answer = answers[level][kata]

        if text.strip() == correct_answer:
            point += 1
            print("Correct! +1 point")
        else:
            print("Wrong!")
            print("Jawaban benar:", correct_answer)

        print("Total point:", point)

    except sr.UnknownValueError:
        print("Suara tidak dapat dikenali.")

    except sr.RequestError as e:
        print(f"Service error: {e}")

    print("\n==============================")
    print("CHALLENGE FINISHED!")
    print("Selamat kamu mendapat :", point, "poin!")
    print("==============================")
    if point == 0:
        print("🗿🗿🗿🗿🗿🗿🗿🗿🗿🗿🗿")