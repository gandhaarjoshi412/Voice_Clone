"""
Convert any audio file to XTTS v2-compatible WAV format.
(22050 Hz, mono, 16-bit PCM)

Usage:
    python convert_audio.py input_file.aac
    python convert_audio.py input_file.mp3 --output my_voice.wav
    python convert_audio.py input_file.m4a --output voice_sample.wav
"""

import argparse
import subprocess
import sys
from pathlib import Path


TARGET_SAMPLE_RATE = 22050
TARGET_CHANNELS = 1
TARGET_FORMAT = "s16"  # 16-bit PCM


def convert(src: Path, dst: Path) -> None:
    """Convert any audio file to XTTS v2-compatible WAV."""
    if not src.exists():
        print(f"Error: Source file not found: {src}")
        sys.exit(1)

    cmd = [
        "ffmpeg",
        "-i", str(src),
        "-ar", str(TARGET_SAMPLE_RATE),
        "-ac", str(TARGET_CHANNELS),
        "-sample_fmt", TARGET_FORMAT,
        str(dst),
        "-y",
    ]

    print(f"Converting: {src.name} -> {dst.name}")
    print(f"  Format : {TARGET_SAMPLE_RATE} Hz, mono, 16-bit PCM")

    try:
        subprocess.run(cmd, check=True, capture_output=True)
        size_mb = dst.stat().st_size / (1024 * 1024)
        print(f"  Done   : {dst} ({size_mb:.2f} MB)")
    except FileNotFoundError:
        print("Error: FFmpeg not found. Install it with:")
        print("  conda install -c conda-forge ffmpeg -y")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error: FFmpeg failed: {e.stderr.decode()}")
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert audio to XTTS v2-compatible WAV")
    parser.add_argument("input", help="Input audio file (aac, mp3, m4a, ogg, flac, etc.)")
    parser.add_argument("--output", "-o", default="voice_sample.wav",
                        help="Output WAV path (default: voice_sample.wav)")
    args = parser.parse_args()

    convert(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
