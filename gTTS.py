from gtts import gTTS

print("===== Text to Speech Converter =====")
#takes text as input
text = input("Enter the text you want to convert to speech: ")
#takes language as input
language = input("Enter language code (example: en, hi, fr): ")
#takes filename as input
filename = input("Enter the audio filename: ")

tts = gTTS(text=text, lang=language)#converts text to speech

tts.save(filename + ".mp3")#saves the file

print("Audio saved successfully as", filename + ".mp3")#shows msg in terminal
