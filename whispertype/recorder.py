import queue
import threading

import pyaudio

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
RECORD_SECONDS = 5


class Recorder:
    def __init__(self, output_queue: queue.Queue):
        self.output_queue = output_queue
        self.audio = None
        self.stream = None
        self.frames: list[bytes] = []
        self.recording = False

    def start(self) -> None:
        if self.recording:
            raise Exception("Recorder is already recording")

        self.frames = []
        self.recording = True
        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=RATE,
            input=True,
            frames_per_buffer=CHUNK,
        )
        threading.Thread(target=self._record_loop).start()

    def _record_loop(self) -> None:
        while self.recording:
            for _ in range(int(RATE / CHUNK * RECORD_SECONDS)):
                if not self.recording:
                    break
                try:
                    data = self.stream.read(CHUNK)  # ty: ignore
                    self.frames.append(data)
                except OSError:
                    if not self.recording:
                        break
                    raise

        self.stream.stop_stream()  # ty: ignore
        self.stream.close()  # ty: ignore
        self.audio.terminate()  # ty: ignore

        audio_record = b"".join(self.frames)
        self.output_queue.put(audio_record)
        self.frames = []

    def stop(self) -> None:
        if not self.recording:
            raise Exception("Recorder is not recording")
        self.recording = False
