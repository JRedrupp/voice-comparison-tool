# Voice Comparison Tool - Setup Guide

A simple guide to compare two voice recordings and determine if they're from the same person.

## What You'll Need

- A computer with **Windows**, **macOS**, or **Linux**
- Two audio files in WAV format (MP3 and FLAC also work)
- About 10 minutes for setup
- Internet connection (to download software)
- **Windows users:** Python installed from [python.org](https://www.python.org/downloads/) (download the latest version)

## Step 1: Download the Files

First, you need these files in a folder on your computer:
- `compare_voices.py` (the main program)
- `generate_samples.py` (optional - for testing)

Create a new folder called `voice-comparison` and save these files there.

## Step 2: Open Terminal/Command Prompt

**On Windows:**
- Press `Windows Key + R`
- Type `cmd` and press Enter
- Or search for "Command Prompt" in the Start menu

**On Mac:**
- Press `Command + Space`
- Type "Terminal" and press Enter

**On Linux:**
- Press `Ctrl + Alt + T`
- Or search for "Terminal" in your applications

## Step 3: Navigate to Your Folder

In the Terminal/Command Prompt, type this command (replace the path with where you saved your files):

**Windows:**
```bash
cd C:\Users\YourUsername\Documents\voice-comparison
```

**Mac/Linux:**
```bash
cd ~/Documents/voice-comparison
```

**Tip for Windows:** You can also type `cd ` (with a space), then drag and drop your folder into the Command Prompt window to auto-fill the path!

## Step 4: Create a Virtual Environment

Copy and paste this command, then press Enter:

**Windows:**
```bash
python -m venv venv
```

**Mac/Linux:**
```bash
python3 -m venv venv
```

**What this does:** Creates an isolated space for the software so it doesn't interfere with other programs on your computer.

**Wait for it to complete** (takes about 10-30 seconds)

**Note:** If you get an error on Mac/Linux, try `python` instead of `python3`

## Step 5: Activate the Virtual Environment

Copy and paste this command:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

**You'll know it worked** when you see `(venv)` appear at the start of your command line, like this:

Windows:
```
(venv) C:\Users\YourName\Documents\voice-comparison>
```

Mac/Linux:
```
(venv) username@computer:~/voice-comparison$
```

## Step 6: Install Required Software

Copy and paste this command (this will take 3-5 minutes):

```bash
pip install resemblyzer librosa
```

**What's happening:**
- The computer is downloading special software that can analyze voices
- You'll see lots of text scrolling - this is normal!
- Wait until you see "Successfully installed" at the end

## Step 7: Add Your Audio Files

Now add your two voice recordings to the `voice-comparison` folder.

**Requirements for your audio files:**
- Format: WAV, MP3, or FLAC
- Length: At least 3-5 seconds of clear speech
- Quality: Better quality = more accurate results
- Content: Actual speaking (not singing, whispering, or with loud background music)

**Rename your files to:**
- `accapella_1.wav` (first voice recording)
- `accapella_2.wav` (second voice recording)

Or, edit the `compare_voices.py` file to use your filenames:

```python
# Find these lines near the bottom of compare_voices.py:
file_1 = "accapella_1.wav"
file_2 = "accapella_2.wav"

# Change them to your filenames:
file_1 = "my_recording_1.wav"
file_2 = "my_recording_2.wav"
```

## Step 8: Run the Comparison

Copy and paste this command:

```bash
python compare_voices.py
```

**(Same command for Windows, Mac, and Linux)**

**What happens:**
1. The program loads the voice analysis model (first time only: downloads ~17MB)
2. Processes both audio files
3. Shows you the similarity score

## Step 9: Understanding the Results

You'll see output like this:

```
Loaded the voice encoder model on cpu in 0.01 seconds.
Generating voiceprints...
------------------------------
Similarity Score: 0.8234
Result: Very high probability it's the same person.
------------------------------
```

### What the Score Means:

| Score Range | Interpretation |
|-------------|----------------|
| **0.75 - 1.00** | Very high probability it's the same person |
| **0.50 - 0.75** | Likely the same person, but with stylistic differences (different emotions, recording quality, age of recordings, etc.) |
| **0.00 - 0.50** | Likely different people |

### Factors That Affect Accuracy:

✅ **Better Results With:**
- Clear, high-quality recordings
- Similar recording conditions (same microphone, room, etc.)
- Natural speaking voice
- Longer recordings (more data to analyze)

❌ **Less Accurate With:**
- Heavy background noise
- Very short clips (under 3 seconds)
- Singing vs speaking
- Whispered vs normal speech
- Phone quality vs studio quality recordings
- Large age difference between recordings

## Testing the Setup (Optional)

Want to test if everything works before using your own files?

Run this command to generate test audio files:

```bash
python generate_samples.py
```

This creates two sample files using computer-generated speech. Then run:

```bash
python compare_voices.py
```

You should see a very high similarity score (around 0.95) since both samples use the same synthetic voice.

## Common Issues and Solutions

### Problem: "command not found: python3"

**Solution:** Try `python` instead of `python3`:
```bash
python -m venv venv
```

### Problem: "No module named 'resemblyzer'"

**Solution:** Make sure you activated the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the start of your command line.

### Problem: "File not found: accapella_1.wav"

**Solution:**
1. Check that your audio files are in the same folder as `compare_voices.py`
2. Make sure the filenames in the script match your actual files
3. Use this command to see what files are in your folder:

**Windows:**
```bash
dir
```

**Mac/Linux:**
```bash
ls
```

### Problem: Very low similarity score for same person

**Possible causes:**
- Very different recording conditions
- One file has heavy background noise
- Different speaking styles (formal vs casual, angry vs calm)
- One recording is much older than the other
- Different recording equipment quality

### Problem: Installation takes forever or fails

**Solution:**
- Check your internet connection
- Try again - sometimes downloads fail
- If on a slow connection, be patient (can take 5-10 minutes)

## Running Comparisons Again

After the initial setup, comparing voices is quick:

1. Open Terminal/Command Prompt
2. Navigate to your folder:
   - Windows: `cd C:\path\to\voice-comparison`
   - Mac/Linux: `cd /path/to/voice-comparison`
3. Activate environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. Replace your audio files or update filenames in the script
5. Run: `python compare_voices.py`

## Deactivating When Done

When you're finished, you can deactivate the virtual environment:

```bash
deactivate
```

The `(venv)` prefix will disappear from your command line.

## Important Notes

- **Privacy:** All processing happens on your computer. Your audio files are not sent anywhere.
- **Accuracy:** This tool is useful for analysis but should not be used as sole evidence for important decisions.
- **Legal:** Make sure you have permission to analyze any voice recordings.

## Additional Windows Notes

### If Python command doesn't work:

Make sure Python was added to your PATH during installation:
1. When installing Python, check "Add Python to PATH"
2. If already installed, reinstall Python and make sure to check this box

### PowerShell users:

If you prefer PowerShell over Command Prompt, the activation command is:
```bash
venv\Scripts\Activate.ps1
```

If you get an error about execution policy, run this first (as Administrator):
```bash
Set-ExecutionPolicy RemoteSigned
```

## Need Help?

If you get stuck:
1. Check the "Common Issues" section above
2. Make sure you followed each step in order
3. Try restarting from Step 4
4. Search for your error message online

## Technical Details (for the curious)

This tool uses:
- **Resemblyzer:** A pre-trained neural network for speaker verification
- **Librosa:** Audio processing library
- **PyTorch:** Machine learning framework

The system creates a unique mathematical "voiceprint" (called an embedding) for each audio sample, then calculates how similar they are using cosine similarity.

---

**Created with ❤️ for easy voice comparison**
