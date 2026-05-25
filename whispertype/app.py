import threading

import pyperclip
import pystray
from PIL import Image, ImageDraw, ImageFont

from .whisper import Whisper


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
    def __init__(self, whisper: Whisper):
        self.whisper = whisper

        self.img_idle = char_to_image("🎤")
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

    def set_icon_in_progress(self):
        self.icon.icon = self.img_progress

    def set_icon_error(self):
        self.icon.icon = self.img_error

    def listen(self) -> None:
        try:
            # TODO: listen for audio
            audio = None
            transribed = self.whisper.transcribe(audio)
            pyperclip.copy(transribed)
        except Exception as e:
            self.icon.notify(str(e))
            self.set_icon_error()
            threading.Timer(2.0, self.set_icon_idle).start()
        else:
            self.set_icon_idle()

    def on_click(self, icon, menu) -> None:
        self.set_icon_in_progress()
        threading.Thread(target=self.listen).start()

    def run(self) -> None:
        self.icon.run()
