"""
Voice Cloning Pipeline — XTTS v2
=================================
Generates speech from text files using a cloned voice via Coqui TTS.

Usage:
    python generate.py

Reads .txt files from ./scripts, outputs .wav files to ./output.
Requires voice_sample.wav as the speaker reference.
"""

import logging
import sys
from pathlib import Path

import torch
from TTS.api import TTS

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SPEAKER_WAV = Path("voice_sample.wav")
SCRIPTS_DIR = Path("scripts")
OUTPUT_DIR = Path("output")
LANGUAGE = "en"
MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# GPU Detection
# ---------------------------------------------------------------------------


def check_gpu() -> str:
    """Detect GPU availability and return the target device string."""
    if torch.cuda.is_available():
        device_name = torch.cuda.get_device_name(0)
        vram = torch.cuda.get_device_properties(0).total_memory / (1024 ** 3)
        log.info("GPU detected: %s (%.1f GB VRAM)", device_name, vram)
        log.info("PyTorch version: %s", torch.__version__)
        log.info("CUDA version: %s", torch.version.cuda)
        return "cuda"
    else:
        log.warning("No CUDA GPU detected — falling back to CPU.")
        log.warning("Generation will be significantly slower on CPU.")
        return "cpu"


# ---------------------------------------------------------------------------
# Model Loading
# ---------------------------------------------------------------------------


def load_model(device: str) -> TTS:
    """Load XTTS v2 model onto the specified device."""
    log.info("Loading model: %s", MODEL_NAME)
    log.info("This may take a moment on first run (model download ~1.8 GB)...")

    tts = TTS(model_name=MODEL_NAME).to(device)

    log.info("Model loaded successfully on [%s].", device.upper())
    return tts


# ---------------------------------------------------------------------------
# Text File Discovery
# ---------------------------------------------------------------------------


def get_text_files(scripts_dir: Path) -> list[Path]:
    """Return a sorted list of .txt files in the scripts directory."""
    if not scripts_dir.exists():
        log.error("Scripts directory not found: %s", scripts_dir.resolve())
        log.error("Create the directory and add .txt files to generate speech.")
        return []

    files = sorted(scripts_dir.glob("*.txt"))

    if not files:
        log.warning("No .txt files found in: %s", scripts_dir.resolve())
    else:
        log.info("Found %d text file(s) in: %s", len(files), scripts_dir.resolve())

    return files


# ---------------------------------------------------------------------------
# Speech Generation
# ---------------------------------------------------------------------------


def generate_speech(
    tts: TTS,
    text: str,
    speaker_wav: Path,
    output_path: Path,
    language: str = LANGUAGE,
) -> bool:
    """
    Generate a WAV file from text using voice cloning.

    Returns True on success, False on failure.
    """
    try:
        tts.tts_to_file(
            text=text,
            speaker_wav=str(speaker_wav),
            language=language,
            file_path=str(output_path),
        )
        return True
    except Exception as exc:
        log.error("Failed to generate speech: %s", exc)
        return False


# ---------------------------------------------------------------------------
# Main Pipeline
# ---------------------------------------------------------------------------


def main() -> None:
    """Run the full voice cloning pipeline."""
    log.info("=" * 60)
    log.info("Voice Cloning Pipeline — XTTS v2")
    log.info("=" * 60)

    # 1. GPU check
    device = check_gpu()

    # 2. Validate speaker WAV
    if not SPEAKER_WAV.exists():
        log.error("Speaker WAV not found: %s", SPEAKER_WAV.resolve())
        log.error(
            "Provide a WAV file (22050 Hz, 16-bit PCM, mono, 6-30 sec) "
            "named '%s' in the project root.",
            SPEAKER_WAV.name,
        )
        sys.exit(1)

    log.info("Speaker WAV: %s", SPEAKER_WAV.resolve())

    # 3. Discover text files
    text_files = get_text_files(SCRIPTS_DIR)
    if not text_files:
        log.error("Nothing to process. Exiting.")
        sys.exit(1)

    # 4. Ensure output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    log.info("Output directory: %s", OUTPUT_DIR.resolve())

    # 5. Load model
    tts = load_model(device)

    # 6. Process each text file
    success_count = 0
    fail_count = 0

    for idx, txt_path in enumerate(text_files, start=1):
        log.info("-" * 50)
        log.info("[%d/%d] Processing: %s", idx, len(text_files), txt_path.name)

        # Read text content
        try:
            text = txt_path.read_text(encoding="utf-8").strip()
        except Exception as exc:
            log.error("Could not read %s: %s", txt_path.name, exc)
            fail_count += 1
            continue

        if not text:
            log.warning("Skipping empty file: %s", txt_path.name)
            fail_count += 1
            continue

        log.info("Text length: %d characters", len(text))

        # Generate output path
        output_path = OUTPUT_DIR / f"{txt_path.stem}_output.wav"

        # Generate speech
        log.info("Generating speech...")
        ok = generate_speech(tts, text, SPEAKER_WAV, output_path)

        if ok:
            size_mb = output_path.stat().st_size / (1024 * 1024)
            log.info("Saved: %s (%.2f MB)", output_path.resolve(), size_mb)
            success_count += 1
        else:
            fail_count += 1

    # 7. Summary
    log.info("=" * 60)
    log.info("Pipeline complete.  Success: %d  |  Failed: %d", success_count, fail_count)
    log.info("=" * 60)


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main()
