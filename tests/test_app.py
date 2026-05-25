from whispertype.app import char_to_image


def test_char_to_image_smoke():
    """Smoke test for font to image conversion"""
    img = char_to_image("α")
    assert img is not None
    assert img.size == (64, 64)
    assert img.mode == "RGBA"
