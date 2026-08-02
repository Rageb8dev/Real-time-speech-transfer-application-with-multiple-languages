import speech_recognition as sr
from googletrans import Translator
import pyttsx3

# Initialize translator and TTS engine
translator = Translator()
tts = pyttsx3.init()

def speak(text, lang="en"):
    """Speak text using pyttsx3."""
    try:
        tts.setProperty("voice", lang)
        tts.say(text)
        tts.runAndWait()
    except Exception as e:
        print(f"[TTS Error] {e}")

def translate_text(text, src_lang, target_lang):
    """Translate text using googletrans."""
    try:
        translated = translator.translate(text, src=src_lang, dest=target_lang)
        return translated.text
    except Exception as e:
        print(f"[Translation Error] {e}")
        return None

def recognize_speech(lang_code):
    """Recognize speech using Google Speech Recognition."""
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language=lang_code)
        print(f"🗣 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand audio.")
    except sr.RequestError as e:
        print(f"❌ API request error: {e}")
    return None

def main():
    print("🌍 Dynamic Speech Translator")
    print("----------------------------")

    # Language selection
    src_lang = input("Enter source language code (e.g., en, fr, es, de, zh-cn): ").strip()
    target_lang = input("Enter target language code: ").strip()

    print("\n🎧 Listening for speech...\n")

    spoken_text = recognize_speech(src_lang)

    if spoken_text:
        translated = translate_text(spoken_text, src_lang, target_lang)
        if translated:
            print(f"🔁 Translated ({target_lang}): {translated}")
            speak(translated, lang=target_lang)

if __name__ == "__main__":
    main()
