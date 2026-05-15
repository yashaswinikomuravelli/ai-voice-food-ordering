import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr

print("Testing your microphone...")

duration = 5
sample_rate = 44100

print("Speak now - you have 5 seconds...")
recording = sd.rec(int(duration * sample_rate),
                   samplerate=sample_rate,
                   channels=1, dtype='int16')
sd.wait()
print("Recording done!")

wav.write("test_audio.wav", sample_rate, recording)

r = sr.Recognizer()
with sr.AudioFile("test_audio.wav") as source:
    audio = r.record(source)

try:
    text = r.recognize_google(audio, language="en-IN")
    print("You said: " + text)
    print("Mic is working!")
except Exception as e:
    print("Error: " + str(e))