import speech_recognition as sr

# Recognizer object banate hain
r = sr.Recognizer()

# Microphone se input lene ke liye
with sr.Microphone() as source:
    print("Kuch bolo...")
    
    # Noise ko hataane ke liye
    r.adjust_for_ambient_noise(source)
    
    # Aawaaz sunte hain
    audio = r.listen(source)
    print("Aawaaz sun li!")

try:
    # Google Speech Recognition se audio ko text mein badalte hain
    text = r.recognize_google(audio, language="en-IN")
    print(f"Recognized Text: {text}")
except sr.UnknownValueError:
    print("Google Speech Recognition tumhari baat samajh nahi paya.")
except sr.RequestError as e:
    print(f"Google Speech Recognition service se error aayi: {e}")