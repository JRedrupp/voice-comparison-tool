from resemblyzer import VoiceEncoder, preprocess_wav
from pathlib import Path
import numpy as np

def calculate_similarity(path_a, path_b):
    # 1. Initialize the encoder (this loads the pre-trained model)
    encoder = VoiceEncoder()

    # 2. Load and preprocess the audio files
    # Resemblyzer automatically handles silence removal and resampling
    wav_a = preprocess_wav(Path(path_a))
    wav_b = preprocess_wav(Path(path_b))

    # 3. Create the embeddings (the mathematical "voiceprint")
    print("Generating voiceprints...")
    embed_a = encoder.embed_utterance(wav_a)
    embed_b = encoder.embed_utterance(wav_b)

    # 4. Calculate Cosine Similarity
    # This measures the angle between the two vectors
    similarity = np.dot(embed_a, embed_b) / (np.linalg.norm(embed_a) * np.linalg.norm(embed_b))

    return similarity

# Replace these with your actual file paths
file_1 = "accapella_1.wav"
file_2 = "accapella_2.wav"

score = calculate_similarity(file_1, file_2)

print("-" * 30)
print(f"Similarity Score: {score:.4f}")

if score > 0.75:
    print("Result: Very high probability it's the same person.")
elif score > 0.5:
    print("Result: Likely the same person, but stylistic differences exist.")
else:
    print("Result: Likely different people.")
print("-" * 30)
