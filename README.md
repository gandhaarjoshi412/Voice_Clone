<p align="center">
  <h1 align="center">🎙️ Voice Clone</h1>
  <p align="center">
    Local voice cloning pipeline powered by <strong>Coqui TTS (XTTS v2)</strong>.<br/>
    Clone any voice from a short audio sample and generate natural-sounding speech from text.
  </p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10-blue?logo=python&logoColor=white" alt="Python 3.10"/>
  <img src="https://img.shields.io/badge/CUDA-12.1-76B900?logo=nvidia&logoColor=white" alt="CUDA 12.1"/>
  <img src="https://img.shields.io/badge/PyTorch-2.2+-EE4C2C?logo=pytorch&logoColor=white" alt="PyTorch"/>
  <img src="https://img.shields.io/badge/TTS-XTTS%20v2-FF6F00" alt="XTTS v2"/>
  <img src="https://img.shields.io/badge/license-CPML-lightgrey" alt="License"/>
</p>

---

## ✨ Features

- **Zero-shot voice cloning** — clone any voice from a 6–30 second WAV sample
- **Batch processing** — drop multiple `.txt` files in `scripts/` and generate all at once
- **GPU accelerated** — ~2.5× faster than real-time on an NVIDIA RTX GPU
- **Natural prosody** — preserves punctuation-based pauses, intonation, and sentence rhythm
- **100% local** — no APIs, no cloud, no data leaves your machine
- **Audio converter included** — convert MP3, AAC, M4A, FLAC to the required WAV format

## 📁 Project Structure

```
voice-clone/
├── generate.py          # Main pipeline — run this to generate voiceovers
├── convert.py           # Audio format converter (any format → WAV)
├── requirements.txt     # Python dependencies
├── voice_sample.wav     # Your speaker reference (you provide this)
├── scripts/             # Input text files go here
│   └── sample.txt       # Example script
└── output/              # Generated WAV files appear here
    └── sample_output.wav
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/voice-clone.git
cd voice-clone
```

### 2. Create Conda Environment

```bash
conda create -n voiceclone python=3.10 -y
conda activate voiceclone
```

### 3. Install Dependencies

```bash
# PyTorch with CUDA 12.1
pip install torch==2.2.2 torchaudio==2.2.2 torchvision==0.17.2 --index-url https://download.pytorch.org/whl/cu121

# Project dependencies
pip install -r requirements.txt
```

### 4. Prepare Your Voice Sample

Record or obtain a **6–30 second** clean audio clip of the target voice.

```bash
# Convert any audio format to the required WAV spec
python convert.py your_recording.mp3
python convert.py your_recording.aac -o voice_sample.wav
python convert.py your_recording.m4a -o voice_sample.wav
```

> **Required format:** 22050 Hz · Mono · 16-bit PCM · `.wav`

### 5. Add Your Scripts

Place `.txt` files with the text you want spoken into the `scripts/` folder:

```
scripts/
├── intro.txt
├── chapter_01.txt
└── outro.txt
```

### 6. Generate

```bash
python generate.py
```

Output WAV files appear in `output/` as `{filename}_output.wav`.

## ⚙️ Configuration

Edit the top of `generate.py` to customize:

```python
SPEAKER_WAV = Path("voice_sample.wav")   # Path to speaker reference
SCRIPTS_DIR = Path("scripts")            # Input text folder
OUTPUT_DIR  = Path("output")             # Output folder
LANGUAGE    = "en"                       # Language code (en, es, fr, de, etc.)
```

XTTS v2 supports **17 languages**: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko, hi.

## 🎤 Voice Sample Tips

| Parameter   | Recommendation                                    |
|-------------|---------------------------------------------------|
| Duration    | **10–15 seconds** (sweet spot for quality)         |
| Environment | Quiet room, no echo, no background noise           |
| Delivery    | Natural pace, clear articulation                   |
| Content     | Normal conversational speech, varied sentences     |
| Avoid       | Music, multiple speakers, heavy compression        |

## 📊 Performance

| Device | Speed (1 min audio) | Notes |
|--------|---------------------|-------|
| GPU    | **10–30 sec**       | Recommended · ≥4 GB VRAM |
| CPU    | **3–10 min**        | Functional but very slow  |

- XTTS v2 uses ~2–3 GB VRAM during inference
- First run downloads the model (~1.8 GB), cached locally after
- The script auto-detects GPU and falls back to CPU if unavailable

## 🔧 Troubleshooting

<details>
<summary><strong>CUDA not detected</strong></summary>

```python
import torch
print(torch.cuda.is_available())  # Should be True
print(torch.__version__)          # Should show +cu121
```

Reinstall PyTorch with the CUDA 12.1 index URL if needed.
</details>

<details>
<summary><strong>Out of Memory (OOM)</strong></summary>

- Close GPU-heavy applications (browsers, games)
- Split long texts into shorter files (< 500 words each)
- XTTS v2 needs ~3 GB VRAM for inference
</details>

<details>
<summary><strong>Model download fails</strong></summary>

- Internet access is required on the first run only
- Cache location: `C:\Users\<user>\AppData\Local\tts\`
- Delete partial downloads and retry if interrupted
</details>

<details>
<summary><strong>Audio sounds robotic or distorted</strong></summary>

- Use a longer, cleaner voice sample (10–15 sec minimum)
- Ensure WAV is 22050 Hz mono 16-bit PCM
- Avoid source audio with music, echo, or heavy compression
</details>

<details>
<summary><strong>ImportError with transformers</strong></summary>

TTS 0.22.0 requires `transformers < 4.47`. If you hit an import error:

```bash
pip install transformers==4.46.3
```
</details>

## 📝 Example Output

```
20:02:27 | INFO | ============================================================
20:02:27 | INFO | Voice Cloning Pipeline — XTTS v2
20:02:27 | INFO | ============================================================
20:02:27 | INFO | GPU detected: NVIDIA GeForce RTX 4060 Laptop GPU (8.0 GB VRAM)
20:02:27 | INFO | PyTorch version: 2.5.1+cu121
20:02:27 | INFO | CUDA version: 12.1
20:03:09 | INFO | Model loaded successfully on [CUDA].
20:03:09 | INFO | [1/1] Processing: sample.txt
20:03:09 | INFO | Text length: 523 characters
20:03:29 | INFO | Saved: output\sample_output.wav (2.16 MB)
20:03:29 | INFO | ============================================================
20:03:29 | INFO | Pipeline complete.  Success: 1  |  Failed: 0
20:03:29 | INFO | ============================================================
```

## 📜 License

This project uses [Coqui XTTS v2](https://github.com/coqui-ai/TTS) which is licensed under the [Coqui Public Model License (CPML)](https://coqui.ai/cpml). The XTTS v2 model is free for **non-commercial use**. For commercial use, a license must be obtained from Coqui.

## 🙏 Acknowledgments

- [Coqui TTS](https://github.com/coqui-ai/TTS) — Open-source text-to-speech engine
- [XTTS v2](https://docs.coqui.ai/en/latest/models/xtts.html) — Cross-language voice cloning model
