# src/audio_pipeline.py
from pathlib import Path
from typing import List
from pydub import AudioSegment

def stitch_audio(files: List[Path], output_path: Path, gap_ms: int = 150) -> None:
    if not files:
        raise ValueError("No audio files to stitch.")

    combined = AudioSegment.empty()
    silence = AudioSegment.silent(duration=gap_ms)
    
    for idx, path in enumerate(files):
        segment = AudioSegment.from_file(path)
        if idx == 0:
            combined += segment
        else:
            combined += silence + segment

    output_path.parent.mkdir(parents=True, exist_ok=True)
    combined.export(output_path, format="mp3")
