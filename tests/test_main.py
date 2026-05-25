from unittest.mock import patch

from click.testing import CliRunner

from whispertype.main import main


def _invoke(args=None):
    runner = CliRunner()
    with (
        patch("whispertype.main.Whisper") as mock_whisper,
        patch("whispertype.main.Recorder"),
        patch("whispertype.main.WhisperTypeApp"),
    ):
        runner.invoke(main, args or [])
        return mock_whisper


def test_lang_auto_passes_none():
    mock_whisper = _invoke(["--lang", "auto"])
    assert mock_whisper.call_args.kwargs["language"] is None


def test_lang_code_passes_through():
    mock_whisper = _invoke(["--lang", "fr"])
    assert mock_whisper.call_args.kwargs["language"] == "fr"


def test_gpu_flag_sets_device():
    mock_whisper = _invoke(["--gpu"])
    assert mock_whisper.call_args.kwargs["device"] == "cuda"
