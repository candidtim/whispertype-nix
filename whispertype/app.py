import queue
import threading

import pyperclip
import pystray
from PIL import Image, ImageDraw, ImageFont

from .recorder import Recorder


def char_to_image(char: str) -> Image.Image:
    """Create a Pillow image from a unicode character."""

    size = 64
    font_size = 60
    bg = (255, 255, 255, 0)
    fg = (0, 0, 0, 255)

    img = Image.new("RGBA", (size, size), bg)
    draw = ImageDraw.Draw(img)

    try:
        # FIXME: cleaner way to find the font?
        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        font = ImageFont.truetype(font_path, font_size)
    except Exception:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), char, font=font)
    x = (size - (bbox[2] - bbox[0])) / 2 - bbox[0]
    y = (size - (bbox[3] - bbox[1])) / 2 - bbox[1]
    draw.text((x, y), char, font=font, fill=fg)

    return img


class WhisperTypeApp:
    def __init__(self, recorder: Recorder, text_queue: queue.Queue):
        self.recorder = recorder
        self.text_queue = text_queue

        self.img_idle = char_to_image("✐")
        self.img_listening = char_to_image("✎")
        self.img_progress = char_to_image("⚙")
        self.img_error = char_to_image("✜")
        self.icon = self.build_icon()

    def build_icon(self):
        menu = pystray.Menu(
            pystray.MenuItem("Toggle dictation", self.on_click),
            pystray.MenuItem("Exit", lambda icon, _: icon.stop()),
        )
        return pystray.Icon(
            name="whispertype",
            title="Whisper Type",
            icon=self.img_idle,
            menu=menu,
        )

    def set_icon_idle(self):
        self.icon.icon = self.img_idle

    def set_icon_listening(self):
        self.icon.icon = self.img_listening

    def set_icon_in_progress(self):
        self.icon.icon = self.img_progress

    def set_icon_error(self):
        self.icon.icon = self.img_error

    def wait_for_transcription(self) -> None:
        try:
            transcribed = self.text_queue.get()
            pyperclip.copy(transcribed)
        # FIXME: no exception can happen here; instead pass errors in queues?
        except Exception as e:
            self.icon.notify(str(e))
            self.set_icon_error()
            threading.Timer(2.0, self.set_icon_idle).start()
        else:
            self.set_icon_idle()

    def on_click(self, icon, menu) -> None:
        if not self.recorder.recording:
            self.set_icon_listening()
            self.recorder.start()
        else:
            self.set_icon_in_progress()
            self.recorder.stop()
            threading.Thread(target=self.wait_for_transcription).start()

    def run(self) -> None:
        self.icon.run()
