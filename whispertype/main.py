import queue

import click

from .app import WhisperTypeApp
from .recorder import Recorder
from .whisper import Whisper

MODEL_SIZES = ["tiny", "base", "small", "medium", "large"]


@click.command()
@click.option(
    "--model",
    default="base",
    show_default=True,
    type=click.Choice(MODEL_SIZES),
    help="Whisper model size.",
)
@click.option(
    "--cpu/--gpu",
    default=True,
    show_default=True,
    help="Run inference on CPU or GPU.",
)
@click.option(
    "--lang",
    default="auto",
    show_default=True,
    help="Language code (e.g. 'en', 'fr') or 'auto' to detect automatically.",
)
def main(model: str, cpu: bool, lang: str):
    device = "cpu" if cpu else "cuda"
    language = None if lang == "auto" else lang

    audio_queue = queue.Queue()
    transcribed_queue = queue.Queue()

    w = Whisper(
        audio_queue,
        transcribed_queue,
        model_name=model,
        device=device,
        language=language,
    )
    w.start()

    recorder = Recorder(audio_queue)
    app = WhisperTypeApp(recorder, transcribed_queue)
    app.run()
