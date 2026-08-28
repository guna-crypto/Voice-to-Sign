# Voice-to-Sign
🤟 VoiceSign - Real-time Speech to Sign Language Converter built with Python. 
Converts spoken words into sign language images using Google Speech Recognition API with intelligent word-level mapping (whole-word signs prioritized over fingerspelling). 
Features a modern dark-themed GUI, dual input modes (voice + text).
# VoiceSign - Speech to Sign Language Converter

Real-time speech-to-sign language translation system that converts spoken words into visual sign language representations using intelligent word-level mapping.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## Features

- 🎤 **Real-time Voice Recognition** - Powered by Google Speech Recognition API
- ⌨️ **Manual Text Input** - Backup option when voice isn't available
- 🧠 **Intelligent Word Mapping** - Prioritizes whole-word signs over letter-by-letter fingerspelling
- 🎨 **Modern Dark UI** - Smooth animations and professional design
- 📚 **Customizable Database** - Easily add your own sign language images
- 💯 **Free & Open Source** - No subscriptions, no hidden costs


## Getting Started

### Prerequisites
- Python 3.8 or higher
- Microphone (for voice input)
- Internet connection (for speech recognition)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/guna_crypto/Voice-to-Sign.git
cd Voice-to-Sign
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Add sign language images**

Create a folder named `sign_language_images` and add your images following this naming convention:
- Letters: `A.png`, `B.png`, ... `Z.png`
- Numbers: `0.png`, `1.png`, ... `9.png`
- Words: `HELLO.png`, `THANK.png`, `YOU.png`, etc. (all uppercase)

4. **Run the application**
```bash
python Sign_lang.py
```

## Built With

- [Python](https://www.python.org/) - Core language
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) - Voice-to-text conversion
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - GUI framework
- [Pillow](https://pillow.readthedocs.io/) - Image processing

## Authors

- Shaik Lathif Ahmad
- Jaddada Guna Vardhan

## Acknowledgments

- Google Speech Recognition API
## 📥 Download Options

### Option 1: Clone with Git (Recommended)
```bash
git clone https://github.com/guna_crypto/Voice-to-Sign.git
```

### Option 2: Download ZIP
1. Click the green **"Code"** button on this repository
2. Select **"Download ZIP"**
3. Extract the ZIP file to your desired location

### Option 3: GitHub CLI
```bash
gh repo clone guna_crypto/Voice-to-Sign

### Option 4: Download Individual Files
Navigate to any file in the repository and click the **"Download raw file"** button (⬇️ icon) to download just that specific file.
