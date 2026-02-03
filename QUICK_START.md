# Quick Start - Voice Comparison Tool

Already set up? Here's a quick reference for all platforms.

## First Time Setup

### Windows
```bash
# 1. Navigate to your folder
cd C:\Users\YourName\Documents\voice-comparison

# 2. Create virtual environment
python -m venv venv

# 3. Activate it
venv\Scripts\activate

# 4. Install software
pip install resemblyzer librosa
```

### Mac/Linux
```bash
# 1. Navigate to your folder
cd ~/Documents/voice-comparison

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate it
source venv/bin/activate

# 4. Install software
pip install resemblyzer librosa
```

---

## Every Time You Use It

### Windows
```bash
# 1. Navigate to folder
cd C:\path\to\voice-comparison

# 2. Activate environment
venv\Scripts\activate

# 3. (Add your .wav files to this folder)

# 4. Run comparison
python compare_voices.py

# 5. When done
deactivate
```

### Mac/Linux
```bash
# 1. Navigate to folder
cd /path/to/voice-comparison

# 2. Activate environment
source venv/bin/activate

# 3. (Add your .wav files to this folder)

# 4. Run comparison
python compare_voices.py

# 5. When done
deactivate
```

---

## Quick File Edit

Need to change the audio filenames?

### Windows - Using Notepad
```bash
notepad compare_voices.py
```

Find these lines and update:
```python
file_1 = "your_file_1.wav"
file_2 = "your_file_2.wav"
```
Save and close.

### Mac/Linux - Using nano
```bash
nano compare_voices.py
```

Find these lines and update:
```python
file_1 = "your_file_1.wav"
file_2 = "your_file_2.wav"
```
Save: `Ctrl+O`, Enter, `Ctrl+X`

---

## Interpreting Results

| Score | Meaning |
|-------|---------|
| **0.75 - 1.00** | Very likely same person |
| **0.50 - 0.75** | Probably same person (check recording quality) |
| **0.00 - 0.50** | Likely different people |

---

## Common Commands

### Windows
```bash
# See files in current folder
dir

# See just .wav files
dir *.wav

# Where am I?
cd

# Check if virtual environment is active
# (look for "(venv)" at start of command line)
```

### Mac/Linux
```bash
# See files in current folder
ls

# See just .wav files
ls *.wav

# Where am I?
pwd

# Check if virtual environment is active
# (look for "(venv)" at start of command line)
```

---

## Troubleshooting One-Liners

### Forgot to activate?
You'll see: `"No module named 'resemblyzer'"`

**Fix:**
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

### File not found?
**Check files are in the right place:**
- Windows: `dir *.wav`
- Mac/Linux: `ls *.wav`

### Start fresh:
```bash
deactivate
```
Then activate again (see commands above)

---

## Keyboard Shortcuts

### Windows (Command Prompt)
- `Ctrl + C` - Stop running program
- `Ctrl + V` - Paste
- `Up Arrow` - Previous command
- `Tab` - Autocomplete filename

### Mac/Linux (Terminal)
- `Ctrl + C` - Stop running program
- `Cmd + V` - Paste
- `Up Arrow` - Previous command
- `Tab` - Autocomplete filename

---

For detailed instructions and troubleshooting, see **SETUP_GUIDE.md**
