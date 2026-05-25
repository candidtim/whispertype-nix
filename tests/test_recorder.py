import queue
from unittest.mock import MagicMock, patch

import pytest

from whispertype.recorder import CHUNK, Recorder


def test_start_raises_if_already_recording():
    r = Recorder(queue.Queue())
    r.recording = True
    with pytest.raises(Exception, match="already recording"):
        r.start()


def test_stop_raises_if_not_recording():
    r = Recorder(queue.Queue())
    with pytest.raises(Exception, match="not recording"):
        r.stop()


def test_start_stop_puts_audio_in_queue():
    output_q = queue.Queue()

    with patch("whispertype.recorder.pyaudio.PyAudio") as mock_pyaudio_cls:
        mock_audio = MagicMock()
        mock_pyaudio_cls.return_value = mock_audio
        mock_stream = MagicMock()
        mock_audio.open.return_value = mock_stream
        mock_stream.read.return_value = b"\x00" * CHUNK

        r = Recorder(output_q)
        r.start()
        r.stop()

        result = output_q.get(timeout=2.0)

    assert isinstance(result, bytes)
