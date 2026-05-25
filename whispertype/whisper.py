import queue
import threading
import warnings

import numpy as np
import whisper

# TODO: make configurable from CLI --model option
#       model sizes: tiny, base, small, medium, large
# TODO: --cpu/--gpu CLI toggle
# TODO: make language configurable with --lang CLI option
# TODO: also support autodetection via special value --lang=auto

# TODO: only do this conditionally, if using CPU:
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")
warnings.filterwarnings(
    "ignore", message="Performing inference on CPU when CUDA is available"
)


class Whisper:
    def __init__(self, input_queue: queue.Queue, output_queue: queue.Queue) -> None:
        self.input_queue = input_queue
        self.output_queue = output_queue

    def _transcribe_loop(self):
        model = whisper.load_model("base")  # , device="cpu")
        while True:
            raw = self.input_queue.get()
            samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            result = model.transcribe(samples)
            self.output_queue.put(result["text"])

    def start(self):
        threading.Thread(target=self._transcribe_loop).start()
