# src/tts_client.py
import os
import toml
import requests
from pathlib import Path
from typing import Dict, List

CONFIG = toml.load(Path("config.toml"))

ELEVEN_BASE = "https://api.elevenlabs.io/v1"

def get_voice_id_for_speaker(speaker: str) -> str:
    tts_cfg = CONFIG["tts"]
    if speaker == "Alice":
        return tts_cfg["voice_id_host_a"]
    elif speaker == "Bob":
        return tts_cfg["voice_id_host_b"]
    else:
        raise ValueError(f"Unknown speaker: {speaker}")

def synthesize_lines(lines: List[Dict[str, str]], output_dir: Path) -> List[Path]:
    """Generate an audio file for each line, return list of Paths in order."""
    tts_cfg = CONFIG["tts"]
    api_key = tts_cfg["api_key"]

    output_dir.mkdir(parents=True, exist_ok=True)

    audio_paths: List[Path] = []

    for idx, line in enumerate(lines):
        voice_id = get_voice_id_for_speaker(line["speaker"])
        text = line["text"]

        url = f"{ELEVEN_BASE}/text-to-speech/{voice_id}"
        headers = {
            "xi-api-key": api_key,
            "Accept": "audio/mpeg",
            "Content-Type": "application/json"
        }
        payload = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.4,
                "similarity_boost": 0.8
            }
        }

        resp = requests.post(url, json=payload, headers=headers)
        resp.raise_for_status()

        out_path = output_dir / f"line_{idx:04d}.mp3"
        with open(out_path, "wb") as f:
            f.write(resp.content)

        audio_paths.append(out_path)

    return audio_paths
