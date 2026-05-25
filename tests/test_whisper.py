import queue
import threading
from unittest.mock import MagicMock, patch

import numpy as np

from whispertype.whisper import Whisper


def test_transcribe_puts_text_in_output_queue():
    input_q = queue.Queue()
    output_q = queue.Queue()

    with patch("whispertype.whisper.whisper") as mock_whisper_mod:
        mock_model = MagicMock()
        mock_whisper_mod.load_model.return_value = mock_model
        mock_model.transcribe.return_value = {"text": "hello world"}

        w = Whisper(input_q, output_q)
        # daemon=True so the infinite loop doesn't block test exit
        t = threading.Thread(target=w._transcribe_loop, daemon=True)
        t.start()

        fake_audio = np.zeros(1024, dtype=np.int16).tobytes()
        input_q.put(fake_audio)

        result = output_q.get(timeout=2.0)

    assert result == "hello world"
