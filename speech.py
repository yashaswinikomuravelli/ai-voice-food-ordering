import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from menu import menu

def record_voice(duration=5):
    print("\n🎙️ Speak your order (5 seconds)...")
    recording = sd.rec(int(duration * 44100),
                       samplerate=44100,
                       channels=1, dtype='int16')
    sd.wait()
    wav.write("order_audio.wav", 44100, recording)
    print("✅ Recording done!")

def voice_to_text():
    r = sr.Recognizer()
    with sr.AudioFile("order_audio.wav") as source:
        audio = r.record(source)
    try:
        text = r.recognize_google(audio, language="en-IN")
        print(f"🗣️ You said: {text}")
        return text
    except:
        print("❌ Could not understand, try again.")
        return None

def understand_order(spoken_text):
    spoken_text = spoken_text.lower()
    
    number_words = {
        "one": 1, "two": 2, "three": 3, "four": 4,
        "five": 5, "six": 6, "seven": 7, "eight": 8,
        "nine": 9, "ten": 10, "a": 1, "an": 1
    }
    
    detected_items = []
    
    for item in menu:
        if item in spoken_text:
            quantity = 1
            words = spoken_text.split()
            for i, word in enumerate(words):
                if word in number_words and i + 1 < len(words):
                    if item in " ".join(words[i:]):
                        quantity = number_words[word]
                        break
                elif word.isdigit():
                    quantity = int(word)
            detected_items.append({"name": item, "quantity": quantity})
    
    return {"items": detected_items}

def calculate_bill(order):
    print("\n===== YOUR ORDER =====")
    total = 0
    for item in order["items"]:
        name = item["name"]
        qty = item["quantity"]
        price = menu[name]["price"]
        subtotal = price * qty
        total += subtotal
        print(f"{name.title()} x{qty}  →  Rs.{subtotal}")
    print(f"----------------------")
    print(f"Total Bill:  Rs.{total}")
    print("======================")
    return total

if __name__ == "__main__":
    record_voice()
    text = voice_to_text()
    if text:
        order = understand_order(text)
        if order["items"]:
            calculate_bill(order)
        else:
            print("❌ No food items detected. Try again!")