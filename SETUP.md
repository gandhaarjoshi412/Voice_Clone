# Voice Cloning Pipeline — Setup Guide

## Environment Setup

```bash
# 1. Create conda environment
conda create -n voiceclone python=3.10 -y
conda activate voiceclone

# 2. Install PyTorch for CUDA 12.1
pip install torch==2.5.1 torchaudio==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121

# 3. Install Coqui TTS
pip install TTS==0.22.0
```

## Voice Sample Preparation

### Recommended WAV Format

| Parameter   | Value            |
|-------------|------------------|
| Sample rate | **22050 Hz**     |
| Bit depth   | **16-bit PCM**   |
| Channels    | **Mono**         |
| Duration    | **6 – 30 sec**   |
| Format      | `.wav`           |

### Tips for Best Results

- Record in a **quiet environment** (no background noise, echo, or music).
- Speak **naturally** — don't read too formally or too casually.
- Avoid long silences at the start or end of the clip.
- A clean **10–15 second** clip yields the best speaker embeddings.

### Convert AAC → WAV (FFmpeg)

```bash
ffmpeg -i voice.aac -ar 22050 -ac 1 -sample_fmt s16 voice_sample.wav
```

If you don't have FFmpeg, install it:
```bash
conda install -c conda-forge ffmpeg -y
```

## Running the Pipeline

```bash
conda activate voiceclone
cd "d:\projects\voice clone"
python generate.py
```

Place `.txt` files in the `scripts/` folder. Output `.wav` files appear in `output/`.

## Performance Notes

| Device | ~Speed (1 min audio) | Notes                         |
|--------|----------------------|-------------------------------|
| GPU    | **10–30 sec**        | Recommended. Requires ≥4 GB VRAM. |
| CPU    | **3–10 min**         | Functional but very slow.     |

- XTTS v2 uses ~2–3 GB VRAM for inference.
- First run downloads the model (~1.8 GB) — subsequent runs load from cache.
- Longer texts take proportionally longer to generate.

## Troubleshooting

### CUDA not detected

```python
import torch
print(torch.cuda.is_available())   # Should print True
print(torch.__version__)           # Should show +cu121
```

If `False`: reinstall PyTorch with the correct CUDA index URL (see step 2 above).

### Out of Memory (OOM)

- Close other GPU applications (browsers, games).
- For very long texts, split them into shorter files (< 500 words each).
- XTTS v2 needs ~3 GB VRAM for inference.

### Model download fails

- Ensure internet access on first run (model is cached locally after).
- Default cache: `~/.local/share/tts/` or `C:\Users\<user>\AppData\Local\tts\`.
- If interrupted, delete the partial download and re-run.

### Audio sounds robotic

- Use a **longer, cleaner** voice sample (10–15 sec minimum).
- Ensure the WAV is **22050 Hz mono 16-bit PCM**.
- Avoid voice samples with music, echo, or compression artifacts.

### Import errors

```bash
# Reinstall TTS and its dependencies
pip install --force-reinstall TTS==0.22.0
```
