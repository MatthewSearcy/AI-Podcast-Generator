# src/main.py
import argparse
from pathlib import Path
from datetime import datetime

import toml

from .llm_client import generate_script
from .script_parser import parse_script
from .tts_client import synthesize_lines
from .audio_pipeline import stitch_audio

CONFIG = toml.load("config.toml")

def run_pipeline(topic: str) -> Path:
    print(f"[1/4] Generating script for topic: {topic!r}")
    script = generate_script(topic)

    print("[2/4] Parsing script...")
    lines = parse_script(script)
    print(f"Parsed {len(lines)} lines.")

    temp_dir = Path("output") / "segments"
    print("[3/4] Synthesizing TTS segments...")
    audio_paths = synthesize_lines(lines, temp_dir)
    print(f"Generated {len(audio_paths)} audio files.")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = Path(CONFIG["output"]["directory"]) / f"podcast_{timestamp}.mp3"

    print("[4/4] Stitching into final file...")
    stitch_audio(audio_paths, output_file)

    print(f"Done! Output saved to: {output_file}")
    return output_file

def main():
    parser = argparse.ArgumentParser(description="AI podcast generator")
    parser.add_argument("topic", help="Topic for the episode, e.g. 'AI and Transhumanism'")
    args = parser.parse_args()
    run_pipeline(args.topic)

if __name__ == "__main__":
    main()
