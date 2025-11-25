# src/audio_pipeline.py
from pathlib import Path
from typing import List
from pydub import AudioSegment

def stitch_audio(files: List[Path], output_path: Path) -> None:
    if not files:
        raise ValueError("No audio files to stitch.")

    combined = AudioSegment.empty()
    for path in files:
        segment = AudioSegment.from_file(path)
        combined += segment

    output_path.parent.mkdir(parents=True, exist_ok=True)
    combined.export(output_path, format="mp3")
