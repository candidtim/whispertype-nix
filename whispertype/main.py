import queue

import click

from .app import WhisperTypeApp
from .recorder import Recorder
from .whisper import Whisper


@click.command()
def main():
    audio_queue = queue.Queue()
    transcribed_queue = queue.Queue()

    whisper = Whisper(audio_queue, transcribed_queue)
    whisper.start()

    recorder = Recorder(audio_queue)
    app = WhisperTypeApp(recorder, transcribed_queue)
    app.run()
