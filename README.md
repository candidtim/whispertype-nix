# Whisper Type

Linux desktop system tray app for local speach-to-text conversion, using
a whisper model.

## Status

Stable. Not distributed. Install and run from source.

## Pre-requisites

- python3-gobject and ayatana-appindicator system libraries; for example, in Fedora:

    dnf install python3-gobject libayatana-appindicator-gtk3

- Python3 and portaudio header files; for example, in Fedora:

    dnf install python3-devel portaudio-devel

## Build

    uv venv --system-site-packages
    uv sync

## Usage

The application is runs as an AppIndicator (a.k.a. an icon in the system tray).
Click the icon to start and stop dictation. Dictated text is copied directly to
the clipboard once transcribed.

AI can make mistakes, verify outputs before hitting "Enter" in Slack.

    uv run whispertype

See `--help` for more details.

## License

MIT License
