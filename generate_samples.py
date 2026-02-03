"""
Generate sample audio files for testing the voice comparison
"""
from gtts import gTTS
import os

# Create two different voice samples with different text
# These will be the same voice (Google TTS) speaking different text
text1 = "Hello, this is a sample voice recording for testing voice comparison algorithms. The quick brown fox jumps over the lazy dog."
text2 = "Good morning, I am speaking different words but with the same voice. This should result in a high similarity score."

# Generate the audio files
print("Generating audio file 1...")
tts1 = gTTS(text=text1, lang='en', slow=False)
tts1.save("accapella_1.wav")

print("Generating audio file 2...")
tts2 = gTTS(text=text2, lang='en', slow=False)
tts2.save("accapella_2.wav")

print("\nAudio files generated successfully!")
print("- accapella_1.wav")
print("- accapella_2.wav")
print("\nNote: Both files use the same TTS voice, so similarity should be high.")
