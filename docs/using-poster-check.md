# Using poster-check with this repo

This repo genuinely depends on
[cinematic-poster-checker](https://github.com/Akhilappu1527/cinematic-poster-video-editing)
(the `poster-check` CLI) to verify finished exports against quality gates
(resolution, fps, duration, audio, loudness, near-still ratio).

## Install

```bash
pip install -r requirements.txt
```

`requirements.txt` pins the checker to the `v0.1.0` release tag on GitHub.
Once the checker is published on PyPI, this becomes
`cinematic-poster-checker>=0.1.0`.

## Check an export

```bash
poster-check export.mp4 --loudness --motion
# or via the wrapper in this repo:
python tools/check_export.py export.mp4 --loudness --motion
```

Requires `ffmpeg`/`ffprobe` on PATH. Exit code 0 means every gate passed.
