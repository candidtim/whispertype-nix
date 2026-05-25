import queue
import threading
import warnings

import numpy as np
import whisper


class Whisper:
    def __init__(
        self,
        input_queue: queue.Queue,
        output_queue: queue.Queue,
        model_name: str = "base",
        device: str = "cpu",
        language: str | None = None,
    ) -> None:
        self.input_queue = input_queue
        self.output_queue = output_queue
        self.model_name = model_name
        self.device = device
        self.language = language

    def _transcribe_loop(self):
        if self.device == "cpu":
            warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")
            warnings.filterwarnings(
                "ignore", message="Performing inference on CPU when CUDA is available"
            )

        model = whisper.load_model(self.model_name, device=self.device)
        while True:
            raw = self.input_queue.get()
            samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            result = model.transcribe(samples, language=self.language)
            self.output_queue.put(result["text"])

    def start(self):
        threading.Thread(target=self._transcribe_loop).start()
