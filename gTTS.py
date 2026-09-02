from gtts import gTTS

print("===== Text to Speech Converter =====")

text = input("Enter the text you want to convert to speech: ")
language = input("Enter language code (example: en, hi, fr): ")
filename = input("Enter the audio filename: ")

tts = gTTS(text=text, lang=language)

tts.save(filename + ".mp3")

print("Audio saved successfully as", filename + ".mp3")
