# whispertype — Agent Instructions

## Quick start

```
uv venv --system-site-packages
uv sync
uv run whispertype
```

System libraries required before `uv sync`: `python3-gobject`, `libayatana-appindicator-gtk3` (Fedora: `dnf install python3-gobject libayatana-appindicator-gtk3`).

## Check script

`check.sh` runs the full verification in order: pytest → ruff format check → ruff import check → ty typecheck. All must pass.

Individual commands:
- `uv run pytest` — run tests
- `uv run ruff format --check` — format check
- `uv run ruff check --extend-select=I` — lint + import sorting
- `uv run ty check` — type checking

## Architecture

Single package. Entry point: `whispertype.main:main` (click CLI).

- `main.py` — click command, wires `Whisper` → `WhisperTypeApp`
- `app.py` — pystray system tray icon, clipboard integration via pyperclip
- `whisper.py` — transcription interface (currently stub; returns `"foo"`)

App draws tray icons from unicode characters using PIL/Pillow. Pillow is not in `pyproject.toml` dependencies — it's pulled transitively by pystray.

## Notes

- Requires Python >=3.14
- Not distributed; run from source only
- `uv venv --system-site-packages` flag is required so the venv can find the system GTK/AppIndicator libraries
