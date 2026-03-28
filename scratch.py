
from gtts import gTTS

text = "Hello, this is a longer speech sample for testing automatic speech recognition systems in a more realistic scenario."

tts = gTTS(text)
tts.save("sample_long.wav")
