#!/usr/bin/env python3
"""SFX sheet edit loudness/motion check using cinematic-poster-checker.

Install: pip install -r requirements.txt
Run: python tools/check_export.py export.mp4 [--loudness] [--motion]
"""
import sys
from cinematic_poster_checker.cli import main

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
