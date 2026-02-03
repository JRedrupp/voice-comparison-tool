# Voice Comparison Tool

A beginner-friendly tool to compare two voice recordings and determine if they're from the same person using AI-powered voice analysis.

## 🎯 What This Does

This tool uses machine learning to analyze voice recordings and calculate how similar they are. It's useful for:
- Verifying if two recordings are from the same speaker
- Audio forensics and analysis
- Voice authentication research
- Educational purposes

## ✨ Features

- **Simple to use** - Just two Python commands to get results
- **Beginner-friendly** - Step-by-step guides for non-technical users
- **Cross-platform** - Works on Windows, Mac, and Linux
- **Privacy-focused** - All processing happens locally on your computer
- **Accurate** - Uses pre-trained neural networks for voice analysis

## 📚 Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete setup instructions for beginners (all platforms)
- **[QUICK_START.md](QUICK_START.md)** - Quick reference for returning users

## 🚀 Quick Start

### 1. Clone this repository
```bash
git clone https://github.com/YOUR_USERNAME/voice-comparison-tool.git
cd voice-comparison-tool
```

### 2. Set up virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install resemblyzer librosa
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install resemblyzer librosa
```

### 3. Add your audio files
Place two audio files (WAV, MP3, or FLAC) in the folder and update the filenames in `compare_voices.py`

### 4. Run the comparison
```bash
python compare_voices.py
```

## 📊 Understanding Results

| Similarity Score | Interpretation |
|-----------------|----------------|
| 0.75 - 1.00 | Very high probability - same person |
| 0.50 - 0.75 | Likely same person (check recording quality) |
| 0.00 - 0.50 | Likely different people |

## 🛠️ Technical Details

This tool uses:
- **[Resemblyzer](https://github.com/resemble-ai/Resemblyzer)** - Pre-trained neural network for speaker verification
- **[Librosa](https://librosa.org/)** - Audio processing and analysis
- **[PyTorch](https://pytorch.org/)** - Machine learning framework

The system creates a mathematical "voiceprint" (embedding) for each audio sample and calculates similarity using cosine distance.

## 📝 Example Output

```
Loaded the voice encoder model on cpu in 0.01 seconds.
Generating voiceprints...
------------------------------
Similarity Score: 0.8734
Result: Very high probability it's the same person.
------------------------------
```

## ⚠️ Important Notes

- **Privacy:** All processing happens locally - your audio files never leave your computer
- **Accuracy:** Best results with clear, high-quality recordings of natural speech
- **Use Cases:** This tool is for analysis and research. Should not be used as sole evidence for legal or critical decisions
- **Ethics:** Ensure you have permission to analyze any voice recordings

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Submit pull requests

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [Resemblyzer](https://github.com/resemble-ai/Resemblyzer) by Resemble AI
- Voice analysis powered by deep learning research in speaker verification

---

**Made with ❤️ for easy voice comparison**
