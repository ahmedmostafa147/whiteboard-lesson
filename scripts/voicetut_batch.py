"""Synthesize many lines with VoiceTut-TTS in one model load (runs on the GPU if available).

Usage: python voicetut_batch.py jobs.json
jobs.json: {"model": "<local dir or HF repo>", "speaker": "Mohamed", "jobs": [{"text": "...", "out": "x.wav"}]}
"""
import json
import sys

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
import torch
from voicetut_tts import VoiceTutTTS

print("cuda:", torch.cuda.is_available(), flush=True)
tts = VoiceTutTTS.from_pretrained(cfg["model"])
for i, j in enumerate(cfg["jobs"], 1):
    tts.synthesize(j["text"], speaker=cfg["speaker"], output=j["out"])
    print(f"  voice {i}/{len(cfg['jobs'])}", flush=True)
