#!/usr/bin/env python3
"""Synthesize Jinguan audio with the confirmed professional female-host voice."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"
DEFAULT_RATE = "+12%"
DEFAULT_PITCH = "+0Hz"
DEFAULT_VOLUME = "+5%"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", help="UTF-8 text file to synthesize")
    parser.add_argument("output", help="Output audio path, usually .mp3")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--rate", default=DEFAULT_RATE)
    parser.add_argument("--pitch", default=DEFAULT_PITCH)
    parser.add_argument("--volume", default=DEFAULT_VOLUME)
    args = parser.parse_args()

    script_path = Path(args.script)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not script_path.exists():
        print(f"script not found: {script_path}", file=sys.stderr)
        return 2

    # Validate UTF-8 early so TTS failures are easier to diagnose.
    script_path.read_text(encoding="utf-8")

    cmd = [
        sys.executable,
        "-m",
        "edge_tts",
        "-v",
        args.voice,
        "--rate",
        args.rate,
        "--pitch",
        args.pitch,
        "--volume",
        args.volume,
        "-f",
        str(script_path),
        "--write-media",
        str(output_path),
    ]

    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as exc:
        print(
            "edge-tts failed. Install or refresh it with: "
            "python3 -m pip install --user edge-tts",
            file=sys.stderr,
        )
        return exc.returncode

    if not output_path.exists() or output_path.stat().st_size == 0:
        print(f"audio was not created: {output_path}", file=sys.stderr)
        return 1

    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

