import click

from .app import WhisperTypeApp
from .whisper import Whisper


@click.command()
def main():
    whisper = Whisper()
    app = WhisperTypeApp(whisper)
    app.run()
