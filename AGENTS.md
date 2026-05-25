# whispertype — Agent Instructions

## Quick start

```
uv venv --system-site-packages
uv sync
uv run whispertype
```

System libraries required before `uv sync` (Fedora):
`python3-gobject`, `libayatana-appindicator-gtk3`, `python3-devel`, `portaudio-devel`.

## Check script

`check.sh` runs the full verification in order: pytest → ruff format check → ruff import check → ty typecheck. All must pass.

Individual commands:
- `uv run pytest` — run tests
- `uv run ruff format --check` — format check
- `uv run ruff check --extend-select=I` — lint + import sorting
- `uv run ty check` — type checking

## Architecture

Single package. Entry point: `whispertype.main:main` (click CLI).

- `main.py` — click command, wires `Recorder` → `Whisper` → `WhisperTypeApp` via two queues
- `recorder.py` — pyaudio capture in a background thread; pushes raw bytes to queue on stop
- `whisper.py` — openai-whisper transcription loop; pulls raw audio, pushes text to queue
- `app.py` — pystray system tray icon; toggles recorder, copies transcribed text to clipboard via pyperclip

Icons are drawn from unicode characters using Pillow (imported directly in `app.py`, not a direct dependency in `pyproject.toml`).

No `__init__.py` in the package — it's a plain package, not a namespace package.

## Notes

- Requires Python >=3.14
- Not distributed; run from source only
- `uv venv --system-site-packages` flag is required so the venv can find the system GTK/AppIndicator libraries
