#!/usr/bin/env python3
"""Dựng lại video mẫu 165 từ code cảnh và các đoạn giọng MP3 đã lưu."""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
JOB = ROOT / 'jobs' / 'hoi-duong-165-v2'
VOICE = ROOT / 'jobs' / 'hoi-duong-165'
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, default=JOB / 'rebuild-output.mp4')
parser.add_argument('--quality', choices=['draft', 'looks', 'delivery'], default='draft')
args = parser.parse_args()
output = args.output.resolve()
original = (JOB / 'hoi-duong-165-v2.mp4').resolve()
if output == original:
    parser.error('Chọn đường dẫn khác với video mẫu đã lưu.')

def run(cmd):
    print('+', ' '.join(map(str, cmd)), flush=True)
    subprocess.run(list(map(str, cmd)), cwd=ROOT, check=True)

run([sys.executable, VOICE / 'assemble.py'])
run([sys.executable, JOB / 'music.py'])
run(['ffmpeg', '-v', 'error', '-y', '-i', VOICE / 'narration.wav', '-i', JOB / 'music.wav',
     '-filter_complex', '[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.95',
     '-ar', '48000', JOB / 'audio.wav'])
run(['node', ROOT / 'engine' / 'render.mjs', JOB / 'scene', '-o', output,
     '--audio', JOB / 'audio.wav', '--quality', args.quality])
