import random
import time
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

words_by_level = {
    "mudah": ["meja", "kemeja", "sepatu", "bendera", "gratis", "rumah", "teman", "kucing", "buku", "musik"],
    "sedang": ["universitas", "teknologi", "anjing", "apel", "pekerjaan", "jalan", "anak", "hujan", "jam", "hati"],
    "sulit": ["kupu-kupu", "perpustakaan", "kulkas", "stroberi", "kereta", "kuning", "sarapan", "petualangan", "berbicara", "bersyukur"],
    "impossible": ["tukang kunci", "menakut-nakuti", "pengering rambut", "perahu", "menyelidiki", "kacang", "berkerut", "menggelitik", "kuda laut", "merah muda"],
}

translator = Translator()
recognizer = sr.Recognizer()

print("=" * 68)
print(r"""
  ____  ____   _    _   _ ___ ____  _   _   ____  _   _ ____  _   _
 / ___||  _ \ / \  | \ | |_ _/ ___|| | | | |  _ \| | | / ___|| | | |
 \___ \| |_) / _ \ |  \| || |\___ \| |_| | | |_) | | | \___ \| |_| |
  ___) |  __/ ___ \| |\  || | ___) |  _  | |  _ <| |_| |___) |  _  |
 |____/|_| /_/   \_\_| \_|___|____/|_| |_| |_| \_\\___/|____/|_| |_|
""")
print("                  LATIHAN BERBICARA BAHASA SPANYOL    ")
print("=" * 68)


level = input("Pilih level (mudah/sedang/sulit/impossible): ").lower().strip()

if level not in words_by_level:
    print("Level nggak ada, masuk ke mudah aja ya.")
    level = "mudah"

word_list = words_by_level[level].copy()
random.shuffle(word_list)

if level == "impossible":
    lives = 1
    points = 50
elif level == "sulit":
    lives = 2
    points = 30
elif level == "sedang":
    lives = 3
    points = 20
else:
    lives = 3
    points = 10

score = 0
streak = 0
print(f"\nGas main! Level: {level.upper()} | Nyawa: {lives} ❤️ | Poin per kata: +{points}")

for word in word_list:
    if lives <= 0:
        break

    print("\n" + "-" * 40)
    print(f"Skor: {score} | Nyawa: {lives} ❤️")
    print(f"Coba apa bahasa Spanyolnya: '{word.upper()}'")

    translated = translator.translate(word, src="id", dest="es")
    answer = translated.text.lower().strip()

    action = input("Tekan ENTER kalau udah siap ngomong atau ketik 'hint' (-5 poin): ").lower().strip()
    if action == "hint":
        if score >= 5:
            score -= 5
            hint_word = answer[0] + " " + " ".join("_" if c != " " else "  " for c in answer[1:])
            print(f"💡 HINT: {hint_word} ({len(answer)} huruf)")
        else:
            print("Skor belum cukup buat pakai hint (minimal 5 poin)!")
        input("Tekan ENTER kalau udah siap ngomong...")

    for count in ["3...", "2...", "1..."]:
        print(count)
        time.sleep(0.5)

    duration = 4
    sample_rate = 44100
    print("Ngomong sekarang...")
    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    wav.write("output.wav", sample_rate, recording)

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="es-ES").lower().strip()
        print("Kamu bilang :", text)
        print("Seharusnya  :", answer)

        if text == answer:
            score += points
            streak += 1
            print(f"Bener! +{points} poin (Streak: {streak}🔥)")
            if streak % 3 == 0:
                lives += 1
                print("💖 COMBO 3X STREAK! Kamu dapet bonus +1 nyawa!")
        else:
            lives -= 1
            streak = 0
            print("Yah salah, nyawa berkurang 1.")

    except sr.UnknownValueError:
        lives -= 1
        streak = 0
        print(f"Suaramu nggak jelas. Jawabannya: {answer} (Nyawa -1)")
    except sr.RequestError as e:
        print(f"Error koneksi: {e}")

print("\n" + "=" * 45)
if lives <= 0:
    print("GAME OVER! Nyawamu udah abis.")
else:
    print("MANTAP! Semua kata berhasil kamu selesaikan!")
print("Total Skor Akhir:", score)
print("=" * 45)
